"""Confirm one-meter module registration and stripe continuity."""
from source.solstice import sun, moon, border, turn, items
from source.mesh import faces

for tile in (sun,moon,border,turn):
    assert items[tile][2] == (1,.12,1)
    faces.clear()
    tile()
    points = [p for polygon,_ in faces for p in polygon]
    for axis in (0,1):
        coords = [p[axis] for p in points]
        assert min(coords) == -.5 and max(coords) == .5
    assert min(p[2] for p in points) == 0 and max(p[2] for p in points) <= .12001
    if tile in (border,turn):
        for axis in (0,1):
            for edge in (-.5,.5):
                stops = {round(p[1-axis],4) for poly,col in faces if col==19
                         for p in poly if abs(p[axis]-edge)<1e-6}
                connected = axis==0 if tile==border else edge>0
                assert stops == ({-.1635,-.1165,.1165,.1635} if connected else set())
print("One-meter bounds and both gold band endpoints verified")
