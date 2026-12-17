"""Check approaches in the press yard."""
from source.pomerill import items,mill
from source.mesh import faces
from math import radians,sin,cos
for fn,(_,_,_,(x,y,h,yaw)) in items.items():
    faces.clear()
    fn()
    a=radians(yaw)
    for points,_ in faces:
        xs=[x+u*cos(a)-v*sin(a) for u,v,z in points]
        ys=[y+u*sin(a)+v*cos(a) for u,v,z in points]
        assert min(xs)>.81 or max(xs)<-.81,fn
print("Clear 1.62 m aisle for loading")
