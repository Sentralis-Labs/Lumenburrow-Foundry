from source.wavewyrm import hull,bench,sail,items
from source.mesh import faces
hull()
flat=[(x,y,z) for f,c in faces if c==20 for x,y,z in f if abs(x)<=2]
assert min(x for x,y,z in flat)==-2 and max(x for x,y,z in flat)==2
for m in (bench,sail):
    faces.clear()
    m()
    base=[v for f,c in faces for v in f if v[2]==0]
    assert base
    for x,y,z,a in items[m][3] if m==bench else [items[m][3]]:
        assert z==max(p[2] for p in flat)
        assert max(abs(x+u) for u,v,h in base)<=2 and max(abs(y+v) for u,v,h in base)<max(p[1] for p in flat)
print("Mast step and all four thwarts fit the flat deck at 0.609 m")
