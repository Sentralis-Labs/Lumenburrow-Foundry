from source.reinwake import track,radius,wheel,car
from source.mesh import faces
for x in [-track/2,track/2]:
    faces.clear()
    wheel(x)
    pts=[p for ring,c in faces for p in ring]
    assert min(abs(u) for u,v,w in pts)>.7
    assert abs(min(w for u,v,w in pts))<1e-6
    assert abs(max(w for u,v,w in pts)-2*radius)<1e-6
print("Verified both wheel contacts, deck clearance and wheel diameter")
