"""Measure portal and wall modules."""
from source.ashlaunder import arch,wall,roof
from source.mesh import faces
for fn,i in [(wall,0),(roof,1)]:
    faces.clear()
    fn()
    pts=[p for ps,_ in faces for p in ps]
    assert min(p[i] for p in pts)==-1 and max(p[i] for p in pts)==1
faces.clear()
arch()
for ps,_ in faces:
    assert min(x for x,y,z in ps)>.61 or max(x for x,y,z in ps)<-.61 or min(z for x,y,z in ps)>2.02
print("Two metre modules and clear 1.22 by 2.02 metre entry")
