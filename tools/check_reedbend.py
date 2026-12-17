"""Check full-width support beneath the capsule travel corridor."""
from source.reedbend import items, proxies, route, route_height, span, platform

(x, start), (x2, end) = route
assert x == x2 and .9 < route_height-.72 < .93
intervals=[]
for fn in (span, platform):
    ax, ay, h, yaw = items[fn][-1]
    assert yaw == 0
    for p in proxies[fn.__name__]:
        u, v, w = p["center"]
        a, b, c = p["size"]
        if abs(h+v+b/2-.72)<1e-5 and abs(ax+u-x)+.30<=a/2:
            intervals.append((w-ay-c/2,w-ay+c/2))
cursor=end
for low, high in sorted(intervals):
    assert low<=cursor+1e-5, (cursor,low)
    cursor=max(cursor,high)
assert cursor>=start
for fn in ("stairs","ramp"):
    tops=[p["center"][1]+p["size"][1]/2 for p in proxies[fn]]
    assert abs(tops[-1]-.72)<1e-6
    assert all(0<b-a<=.181 for a,b in zip([0]+tops,tops))
print("Deck continuously supported, approach steps rise at most 18 cm")

from source.reedbend import hut, stairs
hx, hy, _, _ = items[hut][-1]
sx, sy, _, _ = items[stairs][-1]
assert hx == sx and abs(sy+.662-(hy-.884))<1e-6
for p in proxies["hut"]:
    x,y,z=p["center"]
    w,h,d=p["size"]
    if abs(x)<w/2+.31 and z+d/2>-.31:
        assert y+h/2<=.721 or y-h/2>=2.62, p
print("Hut entrance clear with 1.9 m minimum headroom")
