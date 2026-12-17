from source.siroccourt import vents,arch,stairs
from source.mesh import faces
for model in (vents,arch,stairs):
    faces.clear()
    model()
    vertices=[v for ps,c in faces for v in ps]
    assert abs(max(v[2] for v in vertices)-3)<1e-6
    if model!=stairs:
        assert all(abs(max(s*v[0] for v in vertices)-1.5)<1e-6 for s in [-1,1])
print("Three metre bay and matching top step verified.")