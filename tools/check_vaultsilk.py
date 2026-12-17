from source.vaultsilk import items
from source.mesh import faces
for fn in items:
    faces.clear()
    fn()
    radius=max((x*x+y*y)**.5 for f,c in faces for x,y,z in f)
    height=max(z for f,c in faces for x,y,z in f)
    assert radius<2.9 and height<4.35
    print(fn.__name__,"centre stage radius",round(radius,3),"height",round(height,3))
