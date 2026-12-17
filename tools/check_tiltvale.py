"""Check the mounted envelope across every lane obstruction."""
from source.tiltvale import items,barrier,arch,tent,route
from source.mesh import faces
x=route[0][0]
for fn in [arch,tent,barrier]:
    faces.clear()
    fn()
    placement=items[fn][-1]
    for a,b,c,d in (placement if fn==barrier else [placement]):
        for pts,_ in faces:
            left=min(p[0] for p in pts)+a
            right=max(p[0] for p in pts)+a
            assert right<x-.85 or left>x+.85 or min(p[2] for p in pts)+c>2.9
print("Verified 1.70 m wide, 2.90 m high riding envelope.")
