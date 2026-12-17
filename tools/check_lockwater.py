"""Check deck height, stair landings and low water passage."""
from source.lockwater import items, proxies, quay, bridge
from source.mesh import faces

assert items[quay][2][1] == 1.04
assert len(proxies["steps"]) == 6
for slug in ("steps","bridge"):
    box = proxies[slug][0 if slug=="bridge" else -1]
    assert abs(box["center"][1] + box["size"][1]/2 - 1.04) < .00001
bridge()
for vertices, color in faces:
    xs,ys,zs = zip(*vertices)
    # Preserve a 2 m wide, 0.75 m high clear channel at deck center.
    if min(zs)<.75:
        assert min(xs)>=1 or max(xs)<=-1
assert any(abs(max(v[2] for v in vertices)-1.04)<1e-6 for vertices,c in faces)
print("Deck and landing match at 1.04 m. Two-meter channel verified.")
