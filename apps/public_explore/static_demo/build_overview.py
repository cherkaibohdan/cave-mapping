"""Build the finest overview cells from the same catalog shards used for detail."""
from collections import Counter
import gzip
import hashlib
import json
import math
from pathlib import Path


def build_overview(directory):
    directory = Path(directory)
    def read(path):
        return json.loads(gzip.decompress(path.read_bytes()))

    strings = read(directory / "map-index.bin")["strings"]
    access = list(strings["access"])
    overrides = directory.parent / "austin_pin_data.js"
    cards = {}
    if overrides.is_file():
        cards = json.loads(overrides.read_text(encoding="utf-8").split("window.TerraAustinPinData = ", 1)[1].strip().rstrip(";"))
    counts = Counter()
    step = 90 / 512
    for path in directory.glob("map-[0-9]*.bin"):
        for row in read(path):
            level = cards.get(row[0], {}).get("access") or strings["access"][row[6]]
            if level not in access:
                access.append(level)
            west = min(2047, math.floor((row[3] + 180) / step))
            south = min(1023, math.floor((row[2] + 90) / step))
            counts[west, south, row[4], access.index(level)] += 1
    data = {"access": access, "cells": [[*key, n] for key, n in sorted(counts.items())]}
    raw = json.dumps(data, separators=(",", ":")).encode()
    name = "overview-" + hashlib.sha256(raw).hexdigest()[:16]
    (directory / (name + ".bin")).write_bytes(gzip.compress(raw, compresslevel=9, mtime=0))
    return name
