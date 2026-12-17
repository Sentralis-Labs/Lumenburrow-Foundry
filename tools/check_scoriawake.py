"""Check root contact and crown clearance on the trail."""
from source.scoriawake import items
from source.mesh import faces
from math import radians,cos,sin
for fn,(_,_,_,(x,y,z,yaw)) in items.items():
    faces.clear()
    fn()
    a=radians(yaw)
    pts={p for points,_ in faces for p in points}
    assert min(t for u,v,t in pts)==0
    assert len({(u,v) for u,v,t in pts if t==0})>=5
    assert min(abs(x+u*cos(a)-v*sin(a)) for u,v,t in pts if t<1.8)>.36
print("All roots grounded and lower growth clear of center trail")
