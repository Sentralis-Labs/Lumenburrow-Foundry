from source.madderweft import items
from source.mesh import faces
for m,(_,_,bounds,_) in items.items():
    assert bounds is None
    faces.clear()
    m()
    z=[v[2] for f,c in faces for v in f]
    assert min(z)==0 and max(z)<.03
print("Six decorative textiles with no raised colliders and relief under 30 mm")
