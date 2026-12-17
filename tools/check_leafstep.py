from source.leafstep import bank,stair
from source.mesh import faces
for model in (bank,stair):
    faces.clear()
    model()
    pts=[v for f,c in faces for v in f]
    if model==bank:
        assert max(x for x,y,z in pts)==1.5 and min(x for x,y,z in pts)==-1.5
    else:
        pts=[v for v in pts if abs(v[0])<.61 and v[2]<1.201]
    assert abs(max(z for x,y,z in pts)-1.2)<1e-6
print("3 m bench repeat and 1.2 m rise")