#!/usr/bin/env python3
"""Normalize cave/underground source records into staging-only candidates.

Inputs are JSON files in the shapes actually inspected on 2026-10-19:
  - GrottoCenter GET /api/v1/geoloc/entrances (list) or /api/v1/entrances/{id} (object)
  - OSM Overpass `[out:json]` result ({"elements": [...]})
  - Wikidata SPARQL JSON result ({"results": {"bindings": [...]}})
  - manual document extracts ({"source_kind": "manual", "mentions": [...]})

Output is one JSON file: raw mentions, conservative candidate groups, possible
duplicates (never auto-merged) and explicit counts. Nothing here approves
publication, invents a location, or turns decimal places into accuracy.

Usage: python3 terra_ingest.py OUT.json IN1.json [IN2.json ...]
"""
import json
import math
import re
import sys
from pathlib import Path

SAME_NAME_LINK_MAX_M = 2000   # same base name AND claims within this distance -> same candidate
NEARBY_DISTINCT_M = 150       # different candidates this close -> flagged, not merged

RECORD_LICENSE = {
    "grottocenter": "CC BY-SA 3.0 declared in current API Swagger; "
                    "no per-entrance license field; linked documents have independent rights",
    "osm": "ODbL 1.0 (OpenStreetMap contributors)",
    "wikidata": "CC0 1.0 (Wikidata structured data)",
}


def _num(v):
    if isinstance(v, bool):
        return None
    try:
        value = float(v)
        return value if math.isfinite(value) else None
    except (TypeError, ValueError):
        return None


def _coord(lat, lon, datum, method, source_precision_raw=None):
    original = {"latitude": lat, "longitude": lon}
    lat, lon = _num(lat), _num(lon)
    if lat is None or lon is None:
        return None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return None
    # accuracy_m stays None: no inspected source states a metric accuracy.
    return {"lat": lat, "lon": lon, "datum": datum, "method": method,
            "source_precision_raw": source_precision_raw, "accuracy_m": None,
            "original": original}


def normalize_name(name):
    """Return (base_name, entrance_qualifier). Never infers a category."""
    if not name:
        return None, None
    s = name.strip()
    qualifier = None
    m = re.search(r"\(([^)]*)\)\s*$", s)
    if m and "entrance" in m.group(1).lower():
        qualifier, s = m.group(1).strip(), s[:m.start()]
    else:
        m = re.search(r"\s+[-–]\s+([^-–]*entrance)\s*$", s, re.I) or \
            re.search(r"\s+((?:upper|lower|historic|main|railroad|north|south|east|west)\s+entrance)\s*$", s, re.I)
        if m:
            qualifier, s = m.group(1).strip(), s[:m.start()]
    base = s.lower().replace("’", "'").replace("'", "")
    base = re.sub(r"\bcaves?\b", " ", base)
    base = re.sub(r"[^a-z0-9& ]+", " ", base)
    base = re.sub(r"\s+", " ", base).strip()
    return (base or None), qualifier


def _mention(kind, source_file, rec_id, name, coord, **kw):
    base, qual = normalize_name(name)
    m = {
        "mention_id": f"{source_file}#{kind}:{rec_id}",
        "source_kind": kind,
        "source_file": source_file,
        "source_record_id": str(rec_id),
        "external_ids": {},
        "name": name,
        "aliases": [],
        "base_name": base,
        "entrance_qualifier": qual,
        "is_entrance_record": False,
        "category_evidence": [],
        "coordinate": coord,
        "coordinate_withheld": False,
        "withheld_reason": None,
        "access_evidence": None,
        "sensitivity_flags": [],
        "record_license": RECORD_LICENSE.get(kind),
        "full_document_reuse": None,
        "claim_status": "current_source_record",
    }
    m.update(kw)
    return m


def _withhold(m, reason):
    m["coordinate"] = None
    m["coordinate_withheld"] = True
    m["withheld_reason"] = reason


def parse_grottocenter(data, source_file):
    items = data if isinstance(data, list) else [data]
    out = []
    for it in items:
        if not isinstance(it, dict) or not isinstance(it.get("id"), int) or isinstance(it.get("id"), bool):
            raise ValueError("GrottoCenter record requires a source integer id")
        name = it.get("name")
        coord = _coord(it.get("latitude"), it.get("longitude"),
                       datum=None,
                       method="GrottoCenter contributor entry",
                       source_precision_raw=it.get("precision"))
        cave = it.get("cave") or {}
        m = _mention("grottocenter", source_file, it.get("id"), name, coord,
                     is_entrance_record=True,
                     category_evidence=[{"value": "cave_entrance",
                                         "basis": "GrottoCenter entrance record (UndergroundCavity)"}])
        m["external_ids"]["grottocenter_entrance"] = str(it.get("id"))
        m["source_url"] = f"https://api.grottocenter.org/api/v1/entrances/{it.get('id')}"
        cave_id = it.get("caveId") or cave.get("id")
        if cave_id is not None:
            m["external_ids"]["grottocenter_cave"] = str(cave_id)
        m["aliases"] = [n["name"] for n in it.get("names", []) if n.get("name") and n["name"] != name]
        if "isSensitive" in it:
            if it["isSensitive"] or it.get("isSensitiveLocked"):
                m["sensitivity_flags"].append("source_marked_sensitive")
                _withhold(m, "GrottoCenter isSensitive=true")
        else:
            m["sensitivity_flags"].append("sensitivity_not_reported_by_endpoint")
        if it.get("isDeleted") or it.get("redirectTo"):
            m["sensitivity_flags"].append("deleted_or_redirected_record")
            _withhold(m, "record deleted or redirected; target requires separate review")
        m["dates"] = {k: it.get(k) for k in ("dateInscription", "dateReviewed") if k in it}
        out.append(m)
    return out


def parse_overpass(data, source_file, withhold_access_no=False):
    out = []
    for el in data.get("elements", []):
        tags = el.get("tags", {})
        lat = el.get("lat", (el.get("center") or {}).get("lat"))
        lon = el.get("lon", (el.get("center") or {}).get("lon"))
        coord = _coord(lat, lon, datum="WGS84 (OSM convention)",
                       method="OSM contributor mapping" +
                              (f"; source tag: {tags['source']}" if "source" in tags else ""))
        if coord:
            coord['role'] = 'mapped node' if 'lat' in el else 'feature centroid; not an entrance'
        rec_id = f"{el.get('type')}/{el.get('id')}"
        m = _mention("osm", source_file, rec_id, tags.get("name"), coord,
                     is_entrance_record=tags.get("natural") == "cave_entrance")
        if tags.get("natural") == "cave_entrance":
            m["category_evidence"].append({"value": "cave_entrance", "basis": "OSM tag natural=cave_entrance"})
        if "wikidata" in tags:
            m["external_ids"]["wikidata"] = tags["wikidata"]
        if "access" in tags:
            m["access_evidence"] = f"OSM access={tags['access']}"
            if tags["access"] == "no" and withhold_access_no:
                m["sensitivity_flags"].append("access_no")
                _withhold(m, "OSM access=no; withheld by staging policy pending review")
        out.append(m)
    return out


def parse_wikidata(data, source_file):
    out = []
    for b in data.get("results", {}).get("bindings", []):
        qid = b["item"]["value"].rsplit("/", 1)[-1]
        coord = None
        pt = re.match(r"Point\(\s*(\S+)\s+(\S+)\s*\)", b.get("coord", {}).get("value", ""))
        if pt:  # WKT order is lon lat
            coord = _coord(pt.group(2), pt.group(1), datum="WGS84 (Wikidata P625 default globe)",
                           method="Wikidata P625; method not stated")
        types = b.get("types", b.get("typeLabel", {})).get("value", "")
        m = _mention("wikidata", source_file, qid, b.get("itemLabel", {}).get("value"), coord)
        m["external_ids"]["wikidata"] = qid
        m["category_evidence"] = [{"value": t, "basis": "Wikidata P31"} for t in types.split("|") if t]
        out.append(m)
    return out


def parse_manual(data, source_file):
    out = []
    for i, r in enumerate(data.get("mentions", [])):
        c = r.get("coordinate") or {}
        coord = None
        if c and (c.get("as_reported_in_source") or
                  (c.get("derived_from_source") and c.get("original") and c.get("derivation"))):
            coord = _coord(c.get("lat"), c.get("lon"), datum=c.get("datum"), method=c.get("method"))
            if coord:
                coord.update({k:c.get(k) for k in ("original", "role", "derivation", "accuracy_m")})
        m = _mention("manual", source_file, r.get("source_record_id", i), r.get("name"), coord)
        m["aliases"] = list(r.get("aliases", []))
        m["category_evidence"] = list(r.get("category_evidence", []))
        m["source_url"] = r.get("source_url")
        m["page_ref"] = r.get("page_ref")
        m["claim_status"] = r.get("claim_status", "unverified")
        m["review_key"] = r.get("review_key")
        m["source_date"] = r.get("source_date")
        m["access_evidence"] = r.get("access")
        # Factual metadata license and full-document reuse are separate; never inherit one from the other.
        m["record_license"] = r.get("record_facts_license", "facts_only_paraphrased")
        m["full_document_reuse"] = r.get("document_reuse_status", "unknown")
        if r.get("location_withheld_in_source") or r.get("coordinate_withheld"):
            m["sensitivity_flags"].append("location_redacted_in_source")
            _withhold(m, r.get("withheld_reason") or "location redacted/withheld in original source")
        out.append(m)
    return out


def load(path):
    data = json.loads(Path(path).read_text())
    name = Path(path).name
    if isinstance(data, dict) and data.get("source_kind") == "manual":
        return parse_manual(data, name)
    if isinstance(data, dict) and "elements" in data:
        return parse_overpass(data, name)
    if isinstance(data, dict) and "results" in data and "bindings" in data["results"]:
        return parse_wikidata(data, name)
    if isinstance(data, list) or (isinstance(data, dict) and ("isSensitive" in data or "@type" in data)):
        return parse_grottocenter(data, name)
    raise ValueError(f"unrecognized source format: {path}")


def haversine_m(a, b):
    r = 6371008.8
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dp, dl = p2 - p1, math.radians(b["lon"] - a["lon"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def build(mentions):
    parent = list(range(len(mentions)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    # Source-asserted distinct caves (different GrottoCenter cave ids) are never merged,
    # even transitively through a third record; they surface as possible duplicates instead.
    gc_caves = {i: ({m["external_ids"]["grottocenter_cave"]} if "grottocenter_cave" in m["external_ids"] else set())
                for i, m in enumerate(mentions)}

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri == rj or (gc_caves[ri] and gc_caves[rj] and not gc_caves[ri] & gc_caves[rj]):
            return
        parent[ri] = rj
        gc_caves[rj] = gc_caves[rj] | gc_caves[ri]

    named = [i for i, m in enumerate(mentions) if m["base_name"]]
    for i in named:
        for j in named:
            if j <= i:
                continue
            a, b = mentions[i], mentions[j]
            shared_id = any(a["external_ids"].get(k) and a["external_ids"].get(k) == b["external_ids"].get(k)
                            for k in ("wikidata",))
            same_source_id = any(a["external_ids"].get(k) and a["external_ids"].get(k) == b["external_ids"].get(k)
                                 for k in ("grottocenter_entrance", "grottocenter_cave"))
            reviewed_link = a.get("review_key") and a.get("review_key") == b.get("review_key")
            # Name and proximity flag a possible duplicate; they never prove identity.
            if shared_id or same_source_id or reviewed_link:
                union(i, j)

    groups = {}
    for i in named:
        groups.setdefault(find(i), []).append(i)

    candidates = []
    for idxs in groups.values():
        ms = [mentions[i] for i in idxs]
        if any(m['coordinate_withheld'] for m in ms):
            for m in ms:
                _withhold(m, m['withheld_reason'] or 'Linked source withholds this location; review required')
        plain = [m["name"] for m in ms if not m["entrance_qualifier"]] or [m["name"] for m in ms]
        canonical = sorted(plain, key=lambda n: (-plain.count(n), -len(n), n))[0]
        names = {m["name"] for m in ms} | {a for m in ms for a in m["aliases"]}
        claims = [dict(m["coordinate"], mention_id=m["mention_id"]) for m in ms if m["coordinate"]]
        spread = max((haversine_m(a, b) for a in claims for b in claims), default=None)
        candidates.append({
            "candidate_id": "cand:" + sorted(m["mention_id"] for m in ms)[0],
            "canonical_name": canonical,
            "review_keys": sorted({m["review_key"] for m in ms if m.get("review_key")}),
            "aliases": sorted(names - {canonical}),
            "mention_ids": sorted(m["mention_id"] for m in ms),
            "entrance_mentions": sorted(m["mention_id"] for m in ms if m["is_entrance_record"]),
            "external_ids": sorted({f"{k}:{v}" for m in ms for k, v in m["external_ids"].items()}),
            "category_evidence": [dict(e, mention_id=m["mention_id"]) for m in ms for e in m["category_evidence"]],
            "coordinate_claims": claims,
            "claim_spread_m_between_sources": None if spread is None else round(spread, 1),
            "coordinate_withheld_mentions": sorted(m["mention_id"] for m in ms if m["coordinate_withheld"]),
            "sensitivity_flags": sorted({f for m in ms for f in m["sensitivity_flags"]}),
            "access_evidence": sorted({m["access_evidence"] for m in ms if m["access_evidence"]}),
            "record_licenses": sorted({m["record_license"] for m in ms if m["record_license"]}),
            "full_document_reuse": sorted({m["full_document_reuse"] for m in ms if m["full_document_reuse"]}),
            "geometry": None,
            "public_display_review": "pending",
            "staging_only": True,
            "publication_approved": False,
        })
    candidates.sort(key=lambda c: c["candidate_id"])

    by_id = {m["mention_id"]: m for m in mentions}
    dups = []
    for x in range(len(candidates)):
        for y in range(x + 1, len(candidates)):
            a, b = candidates[x], candidates[y]
            dists = [haversine_m(p, q) for p in a["coordinate_claims"] for q in b["coordinate_claims"]]
            same_base = ({by_id[mid]["base_name"] for mid in a["mention_ids"]} &
                         {by_id[mid]["base_name"] for mid in b["mention_ids"]})
            reason = None
            if dists and min(dists) <= NEARBY_DISTINCT_M:
                reason = "different names, claims within %d m" % NEARBY_DISTINCT_M
            elif same_base:
                reason = "same base name; no verified shared identity"
            if reason:
                dups.append({"candidate_ids": [a["candidate_id"], b["candidate_id"]],
                             "names": [a["canonical_name"], b["canonical_name"]],
                             "min_distance_m": round(min(dists), 1) if dists else None,
                             "reason": reason, "auto_merged": False})

    unnamed = [m["mention_id"] for m in mentions if not m["base_name"]]
    counts = {
        "source_files": len({m["source_file"] for m in mentions}),
        "raw_mentions": len(mentions),
        "entrance_records": sum(m["is_entrance_record"] for m in mentions),
        "unnamed_unassigned_entrances": len(unnamed),
        "unique_place_candidates": len(candidates),
        "candidates_with_multiple_entrance_records": sum(len(c["entrance_mentions"]) > 1 for c in candidates),
        "possible_duplicate_pairs": len(dups),
        "withheld_coordinate_mentions": sum(m["coordinate_withheld"] for m in mentions),
    }
    return {"counts": counts, "candidates": candidates, "possible_duplicates": dups,
            "unassigned_unnamed_mentions": unnamed, "mentions": mentions,
            "staging_only": True, "publication_approved": False}


def run(paths):
    mentions = []
    for p in paths:
        mentions.extend(load(p))
    return build(mentions)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    Path(sys.argv[1]).write_text(json.dumps(run(sys.argv[2:]), indent=2))
