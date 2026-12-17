"""Check generated transition segments, deck and wedge endpoints."""
from source.railbend import quarter,wedge,curve
from source.mesh import faces
for fn,x,path in [(quarter,1.347,[(i*.08-1.115,curve(i*.08)) for i in range(20)]+[(1.115,1.538)]),(wedge,1.066,[(-1.27,.022),(.79,.607),(1.27,.607)])]:
    faces.clear()
    fn()
    for y,z in path:
        for s in (-1,1):
            assert any(abs(a-x*s)+abs(b-y)+abs(c-z)<1e-6 for pts,_ in faces for a,b,c in pts)
    assert all(a<c and b<=d+1e-6 for (a,b),(c,d) in zip(path,path[1:]))
print("Both edges of the curved ramp and wedge meet their decks.")
