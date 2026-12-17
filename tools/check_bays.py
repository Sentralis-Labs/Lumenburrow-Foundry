"""Check a complete four-meter shell from the exported dimensions."""
import json
from pathlib import Path
from math import cos, sin, radians

root = Path("build/timbercross")
db = json.loads((root / "timbercross.json").read_text())
layout = json.loads((root / "layout.json").read_text())["objects"]
joins = {}
for part in ("wall","doorway","window"):
    record = db["timbercross."+part]
    assert record["dimensions_m"][:2] == [2,2.5]
    for x,y,z,angle in layout[part]:
        assert z == .12
        for offset in record["sockets_m"].values():
            dx = offset[0]
            key = (round(x+dx*cos(radians(angle)),5), round(y+dx*sin(radians(angle)),5))
            joins[key] = joins.get(key,0)+1
assert len(joins) == 8 and set(joins.values()) == {2}
assert db["timbercross.floor"]["dimensions_m"] == [2,.12,2]
assert db["timbercross.gable"]["dimensions_m"][0] == 4
assert {tuple(p[:2]) for p in layout["floor"]} == {(x,y) for x in (-1,1) for y in (-1,1)}
assert all(abs(p[2]-2.62)<1e-6 for k in ["roof","gable"] for p in layout[k])
print("Verified eight paired bay joints, floor grid and roof line")
