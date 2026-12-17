from source.veinrise import items
from source.mesh import faces
from math import radians,cos,sin
for model,(_,_,_,(x,y,z,a)) in items.items():
    faces.clear()
    model()
    assert all(abs(x+u*cos(radians(a))-v*sin(radians(a)))>.53 for f,c in faces for u,v,w in f)
print("Clear handling lane through the extraction yard")
