"""Measure paving footprints and the two central approach heights."""
from source.roundsett import items,walk,rose
from source.mesh import faces
grid=set()
for fn,(_,_,_,(x,y,z,a)) in items.items():
    assert z==0 and a%90==0
    grid.add((x,y))
    faces.clear()
    fn()
    for axis in [0,1]:
        coords=[p[axis] for pts,_ in faces for p in pts]
        assert abs(min(coords)+1)<1e-6 and abs(max(coords)-1)<1e-6
    assert sum(abs(z-.2)<1e-6 for pts,_ in faces for x,y,z in pts)>=144
assert grid=={(x,y) for x in [-2,0,2] for y in [-1,1]}
assert abs(items[walk][2][1]-items[rose][2][1])<.07
print("Six aligned paving bases, common curb plane and center step checked")
