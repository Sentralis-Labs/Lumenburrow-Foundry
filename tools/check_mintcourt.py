"""Check bay edges, ridge ends and open doorway."""
from source.mintcourt import wall,vent,roof,door,items
from source.mesh import faces
for fn,i in [(wall,0),(vent,0),(roof,1)]:
    faces.clear()
    fn()
    pts=[p for ps,_ in faces for p in ps]
    assert min(p[i] for p in pts)==-1 and max(p[i] for p in pts)==1
    assert sorted(t[1] for t in items[fn][3])==[-1,1]
    if fn!=roof:
        assert abs(max(z for x,y,z in pts)-2.4)<1e-5
faces.clear()
door()
for pts,_ in faces:
    assert min(x for x,y,z in pts)>1 or max(x for x,y,z in pts)<-1 or min(z for x,y,z in pts)>2.19
print("Two metre bays, 2.4 m eaves, clear two metre doorway")

from source.mintcourt import peak
for fn in (peak,door):
    faces.clear()
    fn()
    for side in (-1,1):
        assert any(min(side*x for x,y,z in ps)<1.89 and max(side*x for x,y,z in ps)>=2
                   and min(z for x,y,z in ps)==0 and max(z for x,y,z in ps)==2.4
                   for ps,_ in faces)
print("Full-height corner posts overlap side frames")
