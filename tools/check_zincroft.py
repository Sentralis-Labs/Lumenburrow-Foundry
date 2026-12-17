from source.zincroft import bay,light,walk,items
from source.mesh import faces
for model in [bay,walk,light]:
    faces.clear()
    model()
    pts=[v for ring,c in faces for v in ring]
    if model==light:
        bottom=sorted(set((y,z) for x,y,z in pts[:8] if z<.25*y+.01))
        assert len(bottom)==2
        for y,z in bottom:
            assert abs(items[light][3][2]-items[bay][3][0][2]+z-(2.302+(.186+y)*.25))<1e-6
    else:
        assert abs(max(p[0] for p in pts)-min(p[0] for p in pts)-3)<1e-6
print("Matched 3 m bays and 1 in 4 skylight pitch")
