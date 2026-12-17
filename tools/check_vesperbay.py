"""Verify arch seats and side-by-side bay spacing."""
from source.vesperbay import items,pier,arch,paving,roof
from source.mesh import faces
pier()
h=max(z for pts,c in faces for x,y,z in pts)
for x,y,z,_ in items[arch][3]:
    assert sorted(a for a,b,c,_ in items[pier][3] if b==y and abs(c+h-z)<1e-6)==[-1.482,1.482]
for fn in [paving,roof]:
    faces.clear()
    fn()
    assert abs(max(abs(x) for pts,c in faces for x,y,z in pts)-1.8)<1e-6
print("3.6 m modules and paired capitals aligned")
