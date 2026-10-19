"""Offline tests for repair_seed_references.py against temporary SQLite stores only."""
import io
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing, redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import repair_seed_references as repair  # noqa: E402

# Actual checkout: <REPO>/apps/public_explore with the audit next to this file.
# Isolated build: this directory sits inside the app, with the audit app-local.
APP = repair.find_app(HERE)
if APP is None:
    raise RuntimeError(f'store.py not found above {HERE}')
sys.path.insert(0, str(APP))
from store import Store, place_document  # noqa: E402

AUDIT_PATH = HERE / 'coordinate-audit.json'
if not AUDIT_PATH.is_file():
    AUDIT_PATH = APP / 'coordinate-audit.json'
UPDATED = json.loads((APP / 'seed.json').read_text(encoding='utf-8'))
AUDIT = {r['place_id']: r for r in json.loads(AUDIT_PATH.read_text(encoding='utf-8'))['records']}
ORIGINAL_RULES = {
    'mammoth-cave': 'Cave entry requires a tour ticket. Reserve ahead and check the route description before booking.',
    'carlsbad-caverns': 'Check the official visitor information for entry reservations, tickets, hours, and available routes before travel.',
    'jewel-cave': 'Review tour options, age limits, reservations, and seasonal availability with the monument.',
    'wind-cave': 'Cave access is by ranger-guided tour only. Check reservations and current tour availability.',
    'staple-bend': 'Use the designated trail and confirm current access with the National Park Service. The tunnel is about two miles from the trailhead.',
    'natural-tunnel': 'Use designated park visitor areas. This listing is for viewing the tunnel, not permission to enter the railway tunnel or tracks.',
}
ORIGINAL = [{**p, 'lat': AUDIT[p['id']]['old_point']['lat'], 'lng': AUDIT[p['id']]['old_point']['lng'],
             'rules': ORIGINAL_RULES[p['id']]} for p in UPDATED]
PRIVATE_NOTE = 'Private gate code 4471 behind the barn'
PRIVATE_PLACE = {'name': 'Unpublished sink entrance', 'type': 'Cave', 'access': 'Permission', 'lat': 38.123456, 'lng': -85.654321,
                 'permission': 'Landowner verbal OK, do not publish', 'geometry': {'type': 'FeatureCollection', 'features': [
                     {'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [-85.654321, 38.123456]}, 'properties': {'name': 'Drop'}},
                     {'type': 'Feature', 'geometry': {'type': 'LineString', 'coordinates': [[-85.654321, 38.123456], [-85.65, 38.12]]}, 'properties': {}}]}}


def dump(path, skip_seeds=False):
    with closing(sqlite3.connect(path)) as db:
        tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
        result = {t: sorted(map(repr, db.execute(f'SELECT * FROM {t}'))) for t in tables}
        if skip_seeds:
            marks = ','.join('?' * len(repair.IDS))
            result['places'] = sorted(map(repr, db.execute(f'SELECT * FROM places WHERE id NOT IN ({marks})', repair.IDS)))
    return result


class RepairTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        store = Store(self.tmp / 'data', seed=False)
        self.db = store.path
        with store.connect() as db:
            for p in ORIGINAL:
                db.execute('INSERT INTO places(id,owner,status,document,updated) VALUES(?,NULL,?,?,?)',
                           (p['id'], 'public', json.dumps(place_document(p)), 1.0))
            for ident in ('alice', 'bob'):
                db.execute('INSERT INTO users(id,email,name,password,created) VALUES(?,?,?,?,1)', (ident, ident + '@example.com', ident, 'x'))
            db.execute("UPDATE users SET role='admin' WHERE id='bob'")
            db.execute("INSERT INTO places(id,owner,status,document,updated) VALUES('own-1','alice','private',?,1)",
                       (json.dumps(place_document(PRIVATE_PLACE)),))
            db.execute("INSERT INTO notes(id,place_id,owner,body,shared,created) VALUES('n1','mammoth-cave','alice',?,0,1)", (PRIVATE_NOTE,))
            db.execute("INSERT INTO notes(id,place_id,owner,body,shared,created) VALUES('n2','own-1','alice','Own place note',0,1)")
            db.execute("INSERT INTO files VALUES('f1','staple-bend','alice','map.txt',5,1,1)")
            db.execute("INSERT INTO saves VALUES('bob','wind-cave')")
        (store.files / 'f1').write_bytes(b'bytes')
        self.original = self.tmp / 'original.json'
        self.updated = self.tmp / 'updated.json'
        self.plan = self.tmp / 'plan.json'
        self.original.write_text(json.dumps(ORIGINAL))
        self.updated.write_text(json.dumps(UPDATED))

    def dry_run(self):
        result = repair.dry_run(str(self.db), self.original, self.updated)
        self.plan.write_text(json.dumps(result))
        return result

    def apply(self):
        return repair.apply(str(self.db), self.original, self.updated, self.plan)

    def seed_rows(self):
        with closing(sqlite3.connect(self.db)) as db:
            return {r[0]: (r[1], json.loads(r[2])) for r in db.execute('SELECT id,version,document FROM places WHERE owner IS NULL')}

    def backups(self):
        return sorted(self.db.parent.glob(self.db.name + '.seed-repair-*.bak'))

    def test_dry_run_plans_six_and_does_not_mutate(self):
        before = dump(self.db)
        plan = self.dry_run()
        self.assertEqual(dump(self.db), before)
        self.assertEqual(plan['count'], 6)
        self.assertEqual({p['id'] for p in plan['places']}, set(repair.IDS))
        self.assertTrue(all(p['version'] == 1 and p['new_version'] == 2 for p in plan['places']))
        self.assertEqual(self.backups(), [])

    def test_apply_updates_six_exactly_and_preserves_other_records(self):
        others = dump(self.db, skip_seeds=True)
        self.dry_run()
        result = self.apply()
        self.assertEqual((result['mode'], result['count']), ('applied', 6))
        self.assertEqual(dump(self.db, skip_seeds=True), others)
        self.assertTrue((self.db.parent / 'files' / 'f1').read_bytes() == b'bytes')
        rows = self.seed_rows()
        self.assertEqual(set(rows), set(repair.IDS))
        for ident, (version, doc) in rows.items():
            self.assertEqual(version, 2)
            self.assertEqual(doc['geometry'], {'type': 'FeatureCollection', 'features': []})
            self.assertEqual(doc['precision'], 'regional')
            official = AUDIT[ident]['official_reference']
            if official:
                self.assertEqual((doc['lat'], doc['lng']), (official['lat'], official['lng']))
                self.assertIn('Map pin: official visitor', doc['rules'])
                self.assertIn('not a', doc['rules'])
            original = next(p for p in ORIGINAL if p['id'] == ident)
            self.assertEqual({k: doc[k] for k in ('source_url', 'permit_url', 'description', 'access', 'name')},
                             {k: original[k] for k in ('source_url', 'permit_url', 'description', 'access', 'name')})
        staple = rows['staple-bend'][1]
        self.assertEqual((staple['lat'], staple['lng'], staple['access']), (40.4, -78.8, 'Trail'))
        self.assertTrue(staple['rules'].startswith('Tunnel interior closed after rockfall'))

    def test_backup_is_private_usable_and_holds_original_rows(self):
        self.dry_run()
        backup = Path(self.apply()['backup'])
        self.assertEqual(self.backups(), [backup])
        if os.name != 'nt':  # Windows has no POSIX permission bits
            self.assertEqual(os.stat(backup).st_mode & 0o777, 0o600)
        with closing(sqlite3.connect(backup)) as db:
            self.assertEqual(db.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
            docs = {r[0]: json.loads(r[1]) for r in db.execute('SELECT id,document FROM places WHERE owner IS NULL')}
            self.assertEqual(docs, {p['id']: place_document(p) for p in ORIGINAL})
            self.assertEqual(db.execute("SELECT body FROM notes WHERE id='n1'").fetchone()[0], PRIVATE_NOTE)

    def test_repeated_apply_is_safe(self):
        self.dry_run()
        self.apply()
        after = dump(self.db)
        self.assertEqual(self.apply()['mode'], 'already-applied')
        self.assertEqual(repair.dry_run(str(self.db), self.original, self.updated)['mode'], 'already-applied')
        self.assertEqual(dump(self.db), after)
        self.assertEqual(len(self.backups()), 1)
        # A later user edit on top of the repair is never overridden.
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("UPDATE places SET version=version+1 WHERE id='jewel-cave'")
        with self.assertRaises(repair.RepairError):
            self.apply()

    def test_conflicts_after_dry_run_change_nothing(self):
        changes = [
            "UPDATE places SET owner='alice' WHERE id='wind-cave'",
            "UPDATE places SET status='private' WHERE id='wind-cave'",
            "UPDATE places SET status='archived' WHERE id='natural-tunnel'",
            "UPDATE places SET version=version+1 WHERE id='mammoth-cave'",
            "UPDATE places SET document=replace(document,'limestone','granite') WHERE id='mammoth-cave'",
        ]
        for sql in changes:
            with self.subTest(sql=sql):
                self.setUp()
                self.dry_run()
                with closing(sqlite3.connect(self.db)) as db, db:
                    db.execute(sql)
                before = dump(self.db)
                with self.assertRaises(repair.RepairError):
                    self.apply()
                self.assertEqual(dump(self.db), before)
                self.assertEqual(self.backups(), [])

    def test_recheck_inside_write_transaction_rolls_back_all(self):
        self.dry_run()
        others = dump(self.db, skip_seeds=True)
        real_backup = repair.backup

        def backup_then_conflict(path, plan):
            target = real_backup(path, plan)
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("UPDATE places SET version=version+1 WHERE id='natural-tunnel'")
            return target
        repair.backup = backup_then_conflict
        try:
            with self.assertRaises(repair.RepairError):
                self.apply()
        finally:
            repair.backup = real_backup
        rows = self.seed_rows()
        self.assertEqual({i: d for i, (v, d) in rows.items()}, {p['id']: place_document(p) for p in ORIGINAL})
        self.assertEqual(rows['natural-tunnel'][0], 2)
        self.assertTrue(all(v == 1 for i, (v, d) in rows.items() if i != 'natural-tunnel'))
        self.assertEqual(dump(self.db, skip_seeds=True), others)

    def test_stale_or_tampered_plan_is_refused(self):
        plan = self.dry_run()
        plan['places'][0]['new_sha256'] = '0' * 64
        self.plan.write_text(json.dumps(plan))
        before = dump(self.db)
        with self.assertRaises(repair.RepairError):
            self.apply()
        self.assertEqual(dump(self.db), before)
        with redirect_stderr(io.StringIO()):
            self.assertEqual(repair.main(['--database', str(self.db), '--original-seed', str(self.original),
                                          '--updated-seed', str(self.updated), '--apply']), 2)
        self.assertEqual(dump(self.db), before)

    def test_owned_or_nonpublic_seed_blocks_dry_run(self):
        for sql in ["UPDATE places SET owner='alice' WHERE id='jewel-cave'", "UPDATE places SET status='pending' WHERE id='jewel-cave'"]:
            with self.subTest(sql=sql):
                self.setUp()
                with closing(sqlite3.connect(self.db)) as db, db:
                    db.execute(sql)
                with self.assertRaises(repair.RepairError):
                    self.dry_run()

    def test_invalid_seed_files_are_refused(self):
        point = {'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [-86.1, 37.2]}, 'properties': {}}
        cases = [
            UPDATED[:5],
            UPDATED + [{**UPDATED[0], 'id': 'extra'}],
            [{**UPDATED[0], 'id': 'other-cave'}] + UPDATED[1:],
            [{**UPDATED[0], 'lat': 'x'}] + UPDATED[1:],
            [{**UPDATED[0], 'lng': 200}] + UPDATED[1:],
            [{**UPDATED[0], 'geometry': {'type': 'FeatureCollection', 'features': [point]}}] + UPDATED[1:],
            [{**UPDATED[0], 'precision': 'exact'}] + UPDATED[1:],
            [{**UPDATED[0], 'description': 'Changed'}] + UPDATED[1:],
            ORIGINAL,
        ]
        for case in cases:
            with self.subTest(case=case[0].get('id')):
                self.updated.write_text(json.dumps(case))
                with self.assertRaises(repair.RepairError):
                    self.dry_run()
        self.updated.write_text('{not json')
        with self.assertRaises(repair.RepairError):
            self.dry_run()
        with self.assertRaises(repair.RepairError):
            repair.dry_run('relative.sqlite3', self.original, self.updated)

    def test_cli_output_contains_no_private_content(self):
        out = io.StringIO()
        args = ['--database', str(self.db), '--original-seed', str(self.original), '--updated-seed', str(self.updated)]
        with redirect_stdout(out):
            self.assertEqual(repair.main(args), 0)
        self.plan.write_text(out.getvalue())
        with redirect_stdout(out):
            self.assertEqual(repair.main(args + ['--apply', '--expected-plan', str(self.plan)]), 0)
        err = io.StringIO()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("UPDATE places SET document=replace(document,'Kentucky',?) WHERE id='mammoth-cave'", (PRIVATE_NOTE,))
        with redirect_stderr(err):
            self.assertEqual(repair.main(args), 2)
        text = out.getvalue() + err.getvalue()
        for secret in (PRIVATE_NOTE, 'Unpublished sink', 'Landowner', '38.123456', 'description', 'Own place note'):
            self.assertNotIn(secret, text)


if __name__ == '__main__':
    unittest.main()
