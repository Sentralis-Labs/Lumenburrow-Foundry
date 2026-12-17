from source.miststep import items,crossing,floor
from source.mesh import faces
crossing()
placements=items[crossing][3]
assert placements[1][1]-placements[0][1]==3
sections=[f for f,c in faces if all(abs(z-floor)<1e-6 for x,y,z in f)]
assert len(sections)==6
ys=sorted((min(v[1] for v in f)+dy,max(v[1] for v in f)+dy) for x,dy,z,r in placements for f in sections)
assert all(abs(b[0]-a[1])<.0021 for a,b in zip(ys,ys[1:]))
print("Twelve walking surfaces level over two joined sections")
