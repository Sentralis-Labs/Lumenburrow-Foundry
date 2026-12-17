from source.dawnclose import items
from source.mesh import faces
for i,(m,(_,_,_,loc)) in enumerate(items.items()):
    assert loc==(-7.5+3*i,0,0,0)
    faces.clear()
    m()
    points=[p for f,c in faces for p in f]
    assert all(abs(x)<=1.50001 and abs(y)<=1.50001 for x,y,z in points)
    assert any(abs(z-.208)<1e-6 for x,y,z in points)
    for f,c in faces:
        if min(y for x,y,z in f)<0 and max(y for x,y,z in f)>-.65 and min(x for x,y,z in f)<1 and max(x for x,y,z in f)>-1:
            assert max(z for x,y,z in f)<.209 or min(z for x,y,z in f)>2.25
print("Six bays with common footprint, gallery level and clear headroom")
