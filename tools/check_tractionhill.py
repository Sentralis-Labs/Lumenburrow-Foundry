"""Check approaches in the tram."""
from source.tractionhill import items,canopy
from source.mesh import faces
from math import radians,sin,cos
for fn,(_,_,_,(x,y,h,yaw)) in items.items():
    faces.clear()
    fn()
    a=radians(yaw)
    for points,_ in faces:
        xs=[x+u*cos(a)-v*sin(a) for u,v,z in points]
        ys=[y+u*sin(a)+v*cos(a) for u,v,z in points]
        assert min(xs)>1.021 or max(xs)<-1.021 or min(z for u,v,z in points)>2.4,fn
print("Clear 2.04 m tram lane with 2.4 m clearance")
