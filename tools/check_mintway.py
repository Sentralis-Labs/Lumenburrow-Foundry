"""Check continuous two-metre width at the six route joins."""
from source.mintway import items,proxies
from source.mesh import faces
for j,m in enumerate(items):
    faces.clear()
    m()
    assert items[m][-1]==(-10+j*4,0,0,0)
    for x in [-2,2]:
        assert any(all(abs(p[2]-.2)<1e-6 for p in f)
                   and sum(p[0]==x and abs(p[1])>=1.10 for p in f)>=2 for f,c in faces)
    for f,c in faces:
        if max(p[2] for p in f)>.31:
            assert min(p[1] for p in f)>=1 or max(p[1] for p in f)<=-1
    for b in proxies[m.__name__]:
        x,y,z=b["center"]
        w,h,d=b["size"]
        assert y+h/2<=.31 or abs(z)-d/2>=1
print("Verified six 4 m modules, 2 m clear width and matching deck endpoints")
