"""Offline, operator-run repair of the six owner-less public seed places.

Existing deployments load seed.json once, so seed edits never reach them. This
script updates exactly those six rows from an original/updated seed pair.
Default is a dry run that prints a plan; --apply needs that plan back, takes an
SQLite online backup next to the database, then rechecks and updates all six
rows in one BEGIN IMMEDIATE transaction (all or none). It touches only
places.document, places.updated and places.version. Output carries IDs,
versions, hashes, public seed coordinates/sources and the backup path; never
stored document text.

  python repair_seed_references.py --database /abs/terra.sqlite3 \
      --original-seed seed-original.json --updated-seed seed.json > plan.json
  python repair_seed_references.py ... --apply --expected-plan plan.json

The app's store.py comes from TERRA_PUBLIC_APP when set (e.g. the deployed
release directory), otherwise from the nearest ancestor that has
apps/public_explore/store.py or store.py itself.
"""
import argparse
import hashlib
import json
import os
import secrets
import sqlite3
import sys
import time
from contextlib import closing
from pathlib import Path


def find_app(start):
    """Nearest ancestor of start with apps/public_explore/store.py, or with store.py itself."""
    for base in (start, *start.parents):
        for app in (base / 'apps' / 'public_explore', base):
            if (app / 'store.py').is_file():
                return app
    return None


def app_path():
    env = os.environ.get('TERRA_PUBLIC_APP')
    if env:
        app = Path(env).resolve()
        if not (app / 'store.py').is_file():
            raise SystemExit(f'TERRA_PUBLIC_APP={env}: store.py not found there')
        return app
    app = find_app(Path(__file__).resolve().parent)
    if app is None:
        raise SystemExit('store.py not found: set TERRA_PUBLIC_APP to the public_explore app directory')
    return app


APP = app_path()
sys.path.insert(0, str(APP))
from store import place_document  # noqa: E402

IDS = ('mammoth-cave', 'carlsbad-caverns', 'jewel-cave', 'wind-cave', 'staple-bend', 'natural-tunnel')
CHANGEABLE = {'lat', 'lng', 'rules'}


class RepairError(Exception):
    pass


def sha256(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def load_seed(path, label):
    try:
        records = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError, UnicodeError):
        raise RepairError(f'{label}: unreadable JSON')
    if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
        raise RepairError(f'{label}: expected a list of places')
    ids = [r.get('id') for r in records]
    if len(ids) != len(IDS) or set(ids) != set(IDS):
        raise RepairError(f'{label}: must contain exactly the six seed IDs')
    result = {}
    for r in records:
        raw_geometry = r.get('geometry', {'type': 'FeatureCollection', 'features': []})
        if not isinstance(raw_geometry, dict) or raw_geometry.get('features') != []:
            raise RepairError(f'{label} {r["id"]}: geometry features are not allowed')
        try:
            doc = place_document(r)
        except ValueError:
            raise RepairError(f'{label} {r["id"]}: invalid place record')
        if doc['precision'] != 'regional':
            raise RepairError(f'{label} {r["id"]}: precision must stay regional')
        result[r['id']] = doc
    return result


def load_seeds(original_path, updated_path):
    original = load_seed(original_path, 'original seed')
    updated = load_seed(updated_path, 'updated seed')
    for ident in IDS:
        changed = {k for k in original[ident] if original[ident][k] != updated[ident][k]}
        if not changed or changed - CHANGEABLE:
            raise RepairError(f'updated seed {ident}: must change, and only lat, lng and rules may change')
    return original, updated


def database_path(value):
    path = Path(value)
    if not path.is_absolute() or not path.is_file():
        raise RepairError('--database must be an absolute path to an existing SQLite file')
    return path


def read_only(path):
    return closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=20))


def inspect(db, original, updated):
    """Classify each seed row as 'pending' (original) or 'applied' (updated)."""
    rows = {}
    for ident in IDS:
        row = db.execute('SELECT owner,status,document,version FROM places WHERE id=?', (ident,)).fetchone()
        if row is None:
            raise RepairError(f'{ident}: place is missing')
        owner, status, document, version = row
        if owner is not None or status != 'public':
            raise RepairError(f'{ident}: place is owned, not public or archived')
        try:
            stored = json.loads(document)
        except ValueError:
            raise RepairError(f'{ident}: stored document is unreadable')
        if stored == original[ident]:
            state = 'pending'
        elif stored == updated[ident]:
            state = 'applied'
        else:
            raise RepairError(f'{ident}: stored document was modified')
        rows[ident] = {'state': state, 'version': version, 'sha256': sha256(document)}
    return rows


def build_plan(path, rows, updated):
    states = {r['state'] for r in rows.values()}
    if states != {'pending'}:
        raise RepairError('places are not all in their original state')
    places = []
    for ident in IDS:
        doc = updated[ident]
        places.append({
            'id': ident, 'version': rows[ident]['version'], 'new_version': rows[ident]['version'] + 1,
            'current_sha256': rows[ident]['sha256'], 'new_sha256': sha256(json.dumps(doc)),
            'lat': doc['lat'], 'lng': doc['lng'], 'source_url': doc['source_url'],
        })
    return {'mode': 'dry-run', 'database': str(path), 'count': len(places), 'places': places}


def dry_run(database, original_seed, updated_seed):
    path = database_path(database)
    original, updated = load_seeds(original_seed, updated_seed)
    with read_only(path) as db:
        rows = inspect(db, original, updated)
    if {r['state'] for r in rows.values()} == {'applied'}:
        return {'mode': 'already-applied', 'database': str(path), 'count': 0, 'ids': list(IDS)}
    return build_plan(path, rows, updated)


def backup(path, plan):
    stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
    target = path.with_name(f'{path.name}.seed-repair-{stamp}-{secrets.token_hex(4)}.bak')
    os.close(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600))
    try:
        source = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=20)
        copy = sqlite3.connect(target)
        try:
            source.backup(copy)
            if copy.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                raise RepairError('backup failed integrity check')
            for item in plan['places']:
                row = copy.execute('SELECT document FROM places WHERE id=?', (item['id'],)).fetchone()
                if row is None or sha256(row[0]) != item['current_sha256']:
                    raise RepairError('backup does not contain the original rows')
        finally:
            source.close()
            copy.close()
        try:
            os.chmod(target, 0o600)
        except OSError:
            pass
    except BaseException:
        target.unlink(missing_ok=True)
        raise
    return target


def apply(database, original_seed, updated_seed, expected_plan):
    path = database_path(database)
    original, updated = load_seeds(original_seed, updated_seed)
    try:
        expected = json.loads(Path(expected_plan).read_text(encoding='utf-8'))
    except (OSError, ValueError, UnicodeError):
        raise RepairError('expected plan: unreadable JSON')
    if not isinstance(expected, dict) or expected.get('mode') != 'dry-run' or not isinstance(expected.get('places'), list):
        raise RepairError('expected plan: not a dry-run plan')
    with read_only(path) as db:
        rows = inspect(db, original, updated)
    states = {r['state'] for r in rows.values()}
    if states == {'applied'}:
        by_id = {p.get('id'): p for p in expected['places'] if isinstance(p, dict)}
        if all(ident in by_id and rows[ident]['version'] == by_id[ident].get('new_version')
               and rows[ident]['sha256'] == by_id[ident].get('new_sha256') for ident in IDS):
            return {'mode': 'already-applied', 'database': str(path), 'count': 0, 'ids': list(IDS)}
        raise RepairError('places were changed after the expected plan was applied')
    plan = build_plan(path, rows, updated)
    if plan != expected:
        raise RepairError('database or seeds differ from the expected plan; run a new dry run')

    backup_path = backup(path, plan)
    db = sqlite3.connect(path, timeout=20, isolation_level=None)
    try:
        db.execute('BEGIN IMMEDIATE')
        try:
            # Recheck under the write lock: nothing may have changed since the backup.
            now = time.time()
            for item in plan['places']:
                row = db.execute('SELECT owner,status,document,version FROM places WHERE id=?', (item['id'],)).fetchone()
                if (row is None or row[0] is not None or row[1] != 'public' or row[3] != item['version']
                        or sha256(row[2]) != item['current_sha256']):
                    raise RepairError(f'{item["id"]}: changed after dry run; nothing was updated')
                cursor = db.execute(
                    "UPDATE places SET document=?,version=version+1,updated=? WHERE id=? AND version=? AND owner IS NULL AND status='public'",
                    (json.dumps(updated[item['id']]), now, item['id'], item['version']))
                if cursor.rowcount != 1:
                    raise RepairError(f'{item["id"]}: update did not apply; nothing was updated')
            db.execute('COMMIT')
        except BaseException:
            if db.in_transaction:
                db.execute('ROLLBACK')
            raise
    finally:
        db.close()
    return {'mode': 'applied', 'database': str(path), 'count': len(plan['places']), 'backup': str(backup_path),
            'places': [{k: p[k] for k in ('id', 'version', 'new_version', 'new_sha256', 'source_url')} for p in plan['places']]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--database', required=True)
    parser.add_argument('--original-seed', required=True)
    parser.add_argument('--updated-seed', required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--expected-plan')
    args = parser.parse_args(argv)
    try:
        if args.apply:
            if not args.expected_plan:
                raise RepairError('--apply requires --expected-plan from a dry run')
            result = apply(args.database, args.original_seed, args.updated_seed, args.expected_plan)
        else:
            result = dry_run(args.database, args.original_seed, args.updated_seed)
    except RepairError as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr)
        return 2
    except sqlite3.Error as exc:
        print(json.dumps({'error': 'SQLite error: ' + type(exc).__name__}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
