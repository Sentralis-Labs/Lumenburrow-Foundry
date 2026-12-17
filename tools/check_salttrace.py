from source.salttrace import items,wagon,yoke
from source.mesh import faces
wagon()
assert max(abs(x) for pts,_ in faces for x,y,z in pts)<1.07
for fn,(_,_,_,(x,y,z,r)) in items.items():
    if fn in (wagon,yoke):
        continue
    faces.clear()
    fn()
    assert min(abs(x+a) for pts,_ in faces for a,b,c in pts)>1.65
print("3.30 m wide road accommodates cart with lateral clearance.")
