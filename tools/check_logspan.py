from source.logspan import items,deck
from source.mesh import faces
for m,(_,_,_,(x,y,z,yaw)) in items.items():
    assert not x%3 and not y%3 and not yaw%90
    faces.clear()
    m()
    pts=[v for f,c in faces for v in f]
    assert all(abs(x)<=1.50001 and abs(y)<=1.50001 for x,y,z in pts)
    for u,v in [(0,-1),(1,0)] if m.__name__=="elbow" else [(0,-1),(1,0),(-1,0)] if m.__name__=="fork" else [(0,-1),(0,1)]:
        assert any(x*u+y*v>1.4 and abs(z-deck)<1e-6 for x,y,z in pts)
print("All road modules fit 3 m footprint and exit at 492 mm")
