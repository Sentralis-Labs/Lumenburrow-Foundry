"""Compare the eight walk surfaces and exit edge with collision and layout."""
from source.spindrift import items,steps,landing,proxies
from source.mesh import faces

def surface(x,y,h):
    assert any(all(abs(c-h)<.0001 for a,b,c in pts) and min(a for a,b,c in pts)<x<max(a for a,b,c in pts) and min(b for a,b,c in pts)<y<max(b for a,b,c in pts) for pts,_ in faces)

steps()
last=-1.376
for i,p in enumerate(proxies["steps"]):
    x,v,z=p["center"]
    w,h,d=p["size"]
    assert abs(-z-d/2-last)<1e-6 and abs(h-(i+1)*.166)<1e-6 and abs(v*2-h)<1e-6
    for a in (-.521,0,.521):
        for b in (-.085,.085):
            surface(a,-z+b,h)
    last=-z+d/2
faces.clear()
landing()
_,_,(W,H,D),(X,Y,Z,_)=items[landing]
assert abs(last+items[steps][-1][1]-Y+D/2)<1e-6
assert abs(H+Z-h)<1e-6 and abs(X-items[steps][-1][0])<1e-6
for a in (-.521,0,.521):
    surface(a,-.799,H)
print("48 stair contacts, three landing contacts and stair exit checked.")
