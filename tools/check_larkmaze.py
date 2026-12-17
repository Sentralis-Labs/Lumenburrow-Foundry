from source.larkmaze import arch,seat,turn,rose,straight,split
from source.mesh import faces
for model in (arch,seat,turn,rose,straight,split):
    faces.clear()
    model()
    pts=[v for f,c in faces for v in f]
    assert abs(max(x for x,y,z in pts)-min(x for x,y,z in pts)-3)<1e-6
    if model==arch:
        assert all(abs(x)>.733 or z>2.32 for x,y,z in pts)
print("3 m pitch across six sections, central passage clear")
