from source.binehill import items
from source.mesh import faces
for model,(_,_,_,(x,y,z,a)) in items.items():
    faces.clear()
    model()
    assert all(abs(x+u)>.448 for f,c in faces for u,v,w in f)
    assert a==0 or all(abs(x)-(u*u+v*v)**.5>.448 for f,c in faces for u,v,w in f)
print("Harvest aisle leaves at least 896 mm clear")
