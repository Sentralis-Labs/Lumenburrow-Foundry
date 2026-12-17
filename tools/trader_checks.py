"""Inspect exported cart clearances in glTF coordinates."""
import json
import struct
from pathlib import Path

folder = Path("build/traders")
records = json.loads((folder / "manifest.json").read_text())
assert set(records) == {"cinderfair.balance", "cinderfair.handcart"}
cart = records["cinderfair.handcart"]
scale = records["cinderfair.balance"]
assert not scale["collision_boxes_m"] and len(cart["collision_boxes_m"]) == 3
assert cart["sockets_m"]["cargo"] == [0, .53, 0]
crate = json.loads(Path("catalog/assets.json").read_text())["cinderfair.crate"]
assert all(abs(edge[0]) < .44 and abs(edge[2]) < .55 for edge in crate["bounds_m"])
assert scale["bounds_m"][0][1] == 0
assert abs(scale["bounds_m"][0][0] + scale["bounds_m"][1][0]) < .001


def vertices(record):
    data = (folder / record["file"]).read_bytes()
    size, = struct.unpack_from("<I", data, 12)
    doc = json.loads(data[20:20+size])
    index = doc["meshes"][0]["primitives"][0]["attributes"]["POSITION"]
    view = doc["bufferViews"][doc["accessors"][index]["bufferView"]]
    start = 28+size+view.get("byteOffset", 0)
    return list(struct.iter_unpack("<fff", data[start:start+view["byteLength"]]))


points = vertices(cart)
for side in (-1, 1):
    wheel = [(y,z) for x,y,z in points if .56 < x*side < .70]
    assert min(y for y,z in wheel) == 0
    assert abs(max(y for y,z in wheel)-.8) < .001
    assert all(abs(extreme(z for y,z in wheel)-limit) < .001
               for extreme,limit in [(min,-.4),(max,.4)])
    hub = [(y,z) for x,y,z in points if x*side > .73]
    for axis, target in enumerate((.4,0)):
        values = [p[axis] for p in hub]
        assert abs((min(values)+max(values))/2-target) < .001
    assert any(abs(x-side*.28)<.14 and abs(y-.15)<.001 for x,y,z in vertices(scale))
# Reject any triangle bounds entering the loaded crate plus 20 mm side clearance.
low, high = crate["bounds_m"]
for start in range(0,len(points),3):
    xs, ys, zs = zip(*points[start:start+3])
    if max(ys) > .531:
        assert (max(xs) <= low[0]-.02 or min(xs) >= high[0]+.02 or
                max(zs) <= low[2]-.02 or min(zs) >= high[2]+.02), start
assert any(abs(y-.53)<.001 and abs(x)<.1 for x,y,z in points)
print("Verified trader selection, wheel contacts, axle centers, cargo clearance and twin pans")

# Preserve clear space between the tray rim and left pan in the market demo.
from source.market import layout
tray = json.loads(Path("catalog/assets.json").read_text())["cinderfair.apples"]
right_edge = layout["apples"][0][0] + tray["bounds_m"][1][0]
left_pan = layout["balance"][0][0] + scale["bounds_m"][0][0]
assert left_pan - right_edge >= .05
