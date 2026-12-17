"""Verify the deck spans the full capsule path, including the narrower ends."""
from source.lockmere import proxies, route, route_height
(x,start),(x2,end)=route
assert x==x2 and abs(route_height-.914-.64)<1e-6
intervals=[]
for p in proxies["barge"]:
    a,h,z=p["center"]
    w,b,d=p["size"]
    if abs(h+b/2-.64)<1e-6 and abs(x-a)+.3 < w/2:
        intervals.append((z-d/2,z+d/2))
cursor=end-.3
for lo,hi in sorted(intervals):
    assert lo<=cursor+1e-6
    cursor=max(cursor,hi)
assert cursor>=start+.3
print("Covered from bow to stern along test route")
