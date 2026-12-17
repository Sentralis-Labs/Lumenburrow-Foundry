from source.gullflare import foot,drum,gallery,lantern,crown,items
from source.mesh import faces
height=0
for obj in [foot,drum,drum,gallery,lantern,crown]:
    loc=items[obj][-1]
    assert any(abs(p[2]-height)<.00001 for p in (loc if isinstance(loc,list) else [loc]))
    faces.clear()
    obj()
    z=[p[2] for pts,c in faces for p in pts]
    assert min(z)==0
    height+=max(z)
assert abs(height-14.905)<.00001
print("All six sections form a 14.905 m continuous stack.")
