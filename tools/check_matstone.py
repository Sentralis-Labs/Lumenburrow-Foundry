from source.matstone import press
from source.mesh import faces

faces.clear()
press()
z=.376
for n in range(7):
    ring=[v for f,c in faces if c==20+n%2 for v in f if abs(v[2]-z-.061)<1e-6]
    assert len(ring)>=10
    assert all(abs(x*x+y*y-.475**2)<1e-6 and abs(x)<.6265 for x,y,h in ring)
    z+=.084
assert any(c==17 and all(abs(v[2]-z)<1e-6 for v in f) for f,c in faces)
assert any(c==24 and all(abs(v[2]-.376)<1e-6 for v in f) for f,c in faces)
print("Seven aligned mats between stone tray and press head")
