"""Public field observations selected from the shared Austin Gaia account."""
import json
import re
from datetime import date
from pathlib import Path


def public_observations():
    records = json.loads(Path(__file__).with_name("austin_field_records.json").read_text(encoding="utf-8"))
    places = []
    for record in records:
        day = date.fromisoformat(record["date"])
        slug = re.sub(r"[^a-z0-9]+", "-", record["name"].lower().replace("’", "")).strip("-")
        credit = f"Contributed from the shared Austin Gaia collection · {day.strftime('%b')} {day.day}, {day.year}."
        places.append({
            "id": "austin-field-" + slug, "name": record["name"], "region": "Austin, Texas",
            "type": record["kind"], "access": record.get("access", "Unknown"),
            "lat": record["lat"], "lng": record["lng"], "field_contribution": True,
            "description": record.get("description", ""), "rules": credit,
            "source_url": record.get("source_url", ""), "permit_url": "",
            "precision": "regional" if record.get("regional") else "exact",
            "sensitive": record.get("regional", False), "geometry": {"type": "FeatureCollection", "features": []},
            "version": 1, "status": "public",
        })
    return places
