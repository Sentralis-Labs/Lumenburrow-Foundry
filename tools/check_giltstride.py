from source.giltstride import items
from source.mesh import faces
from math import hypot
for fn in items:
    faces.clear()
    fn()
    pts=[v for f,c in faces for v in f]
    assert min(v[2] for v in pts)==0
    assert abs(max(v[2] for v in pts)-2.65)<1e-6
    assert max(hypot(x,y) for x,y,z in pts)<1.25
print("Six 2.65 metre mounts within a 1.25 metre radius each")
