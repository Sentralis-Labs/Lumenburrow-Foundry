"""Hosted seven-object Studio review fixture, isolated from the full demo."""
import json
from pathlib import Path
from . import build

rows = [
    ["lockhouse.entry",0,0,-2,0,"",""],
    ["village.door",0,.125,-2,0,"",""],
    ["pearbell.drop",-2,0,-2,0,"",""],
    ["capnook.seat",2,0,-2,0,"",""],
    ["cupule.lamp",-4,0,-2,0,"",""],
    ["village.storage",4,0,-2,0,"",""],
    ["village.gate",0,0,2,180,"",""],
]
records = json.loads((build.OUT/"manifest.json").read_text())["assets"]
selected = {}
target = build.OUT/"sample"
target.mkdir()
for row in rows:
    key = row[0]
    selected[key] = dict(records[key],individual=records[key]["file"])
    selected[key]["individual"] = str(Path(selected[key]["individual"]).resolve())
build.OUT = target
build.combine(selected)
build.verify_library(selected)
build.package(selected,rows)
(target/"sources.json").write_text(json.dumps({k:records[k]["sha256"] for k in selected},indent=2))

