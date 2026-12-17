from source.cinnapool import pool,items,pads,fish,deck,island,irises
from source.mesh import faces
def level(fn,c=None):
    faces.clear()
    fn()
    return items[fn][3][2]+max(z for f,k in faces if c is None or k==c for x,y,z in f)
water=level(pool,24)
assert abs(water-.548)<1e-5
for fn in [fish,irises,island,pads,deck]:
    assert items[fn][3][2]<water<level(fn)
print("Water at .548 m, all inserts intersect the surface")
