"""Check approaches in the guard."""
from source.cairnwatch import items,shelter
from source.mesh import faces
from math import radians,sin,cos
for fn,(_,_,_,(x,y,h,yaw)) in items.items():
    faces.clear()
    fn()
    a=radians(yaw)
    for points,_ in faces:
        xs=[x+u*cos(a)-v*sin(a) for u,v,z in points]
        ys=[y+u*sin(a)+v*cos(a) for u,v,z in points]
        assert min(xs)>.674 or max(xs)<-.674 or min(z for u,v,z in points)>2.11,fn
print("Clear 1.34 m guard lane with 2.11 m clearance")
