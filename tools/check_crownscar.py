"""Measure authored mesh spans and horizontal collision seams."""
from source.crownscar import items,gate,curtain,arrow,steps,proxies
from source.mesh import faces

last=-4
for fn in (curtain,gate,steps,arrow):
    faces.clear()
    fn()
    size,(x,y,z,yaw)=items[fn][2:]
    assert y==z==yaw==0
    span=4 if fn==gate else 2
    xs=[p[0]+x for pts,_ in faces for p in pts]
    assert min(xs)==last==x-span/2 and max(xs)==x+span/2
    if fn==gate:
        left,right,lintel=proxies["gate"]
        assert abs(left["center"][0]-left["size"][0]/2+2)<1e-6
        assert abs(right["center"][0]+right["size"][0]/2-2)<1e-6
        assert lintel["size"][0]==4
    else:
        assert size[0]==span
    last=max(xs)
assert last==6
print("Measured all three wall joins including both portal edges.")
