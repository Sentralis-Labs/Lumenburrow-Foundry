"""Check hub and shaft alignment, rotor sweep and deck-to-cap placement."""
from source.oatwatch import tower,cap,sails,items
from source.mesh import faces
def points(fn):
    faces.clear()
    fn()
    x,y,z,_=items[fn][3]
    return [(x+a,y+b,z+c) for vertices,_ in faces for a,b,c in vertices]

base=points(tower)
top=points(cap)
wheel=points(sails)
assert max(p[2] for p in base)==min(p[2] for p in top)
shaft=[p for p in top if abs(p[1]-min(t[1] for t in top))<1e-5]
for i in (0,2):
    assert abs(sum(p[i] for p in shaft)/len(shaft) - (min(p[i] for p in wheel)+max(p[i] for p in wheel))/2)<1e-5
assert min(p[1] for p in wheel)<shaft[0][1]<max(p[1] for p in wheel)
assert 4.8-max((x*x+(z-4.8)**2)**.5 for x,y,z in wheel)>2.3
assert max(p[1] for p in wheel)<min(p[1] for p in base)
print("Centered sail hub, shaft engagement and tower separation verified")
