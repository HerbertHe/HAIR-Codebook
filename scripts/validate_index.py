#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Check indexed files, counts, source license and basic Wig JSON structure."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with (root / "家电码表索引.csv").open(encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))
paths = set()
for row in rows:
    p = Path(row["输出文件"])
    assert not p.is_absolute() and ".." not in p.parts, p
    assert p not in paths, p
    paths.add(p)
    assert row["许可"] in {"MIT", "CC0-1.0", "GPL-3.0-only"}, p
    doc = json.loads((root / p).read_text(encoding="utf-8"))
    assert doc["format"] == row["格式"], p
    assert doc["format"] in {"hair-wig/3", "hair-wig/4", "hair-wig/5"}, p
    assert len(doc.get("signals", [])) == int(row["按键数"]), p
    if row["媒介"] == "RF":
        assert all(sig["rf"]["frequency_hz"] == int(row["频率Hz"]) for sig in doc["signals"]), p
actual = {p.relative_to(root) for p in root.rglob("*.wig.json")}
assert paths == actual, (paths - actual, actual - paths)
print(f"Validated {len(paths)} indexed Wig files")
