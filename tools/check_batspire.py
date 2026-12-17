"""Check the actual triangles over the route including decorative bats."""
from source.batspire import items,arch,colony
from source.mesh import faces
for fn in (arch,colony):
    faces.clear()
    fn()
    height=items[fn][3][2]+min(z for pts,c in faces if min(a for a,b,z in pts)<=.32 and max(a for a,b,z in pts)>=-.32 for a,b,z in pts)
    print(fn.__name__,height)
    assert height>2.2
