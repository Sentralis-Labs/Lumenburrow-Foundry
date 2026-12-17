from source.siltvault import bank,items,tunnel,overflow,plank
from source.mesh import faces
for m in (tunnel,overflow):
    faces.clear()
    m()
    pts=[v for f,c in faces for v in f]
    assert max(abs(y) for x,y,z in pts)==1.5
    assert any(min(x for x,y,z in f)>.77 and all(abs(z-bank)<1e-5 for x,y,z in f) for f,c in faces)
    for f,c in faces:
        xs,ys,zs=zip(*f)
        assert max(zs)<=bank+.0001 or min(zs)>bank+1.9 or max(xs)<.87 or min(xs)>1.61
assert items[tunnel][3][1]-items[overflow][3][1]==3
assert abs(items[plank][3][2]+.2125-bank)<.001
print("Channel pitch, bank height and right-side service clearance checked")
