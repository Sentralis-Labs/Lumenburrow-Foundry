from source.gillsong import items,stairs,proxies
from math import cos,sin,radians
from source.mesh import faces
stairs()
x,y,_,r=items[stairs][-1]
r=radians(r)
edge=[(x+u*cos(r)-v*sin(r),y+u*sin(r)+v*cos(r)) for pts,_ in faces for u,v,h in pts if abs(h-1.008)<1e-6]
for s in [-1,1]:
    assert any(abs(a-s*.668)<1e-5 and abs(b+2.4)<1e-5 for a,b in edge)
assert abs(proxies["stairs"][-1]["size"][1]-1.008)<1e-5
print("Top curved tread meets both porch edges at 1.008 m.")
