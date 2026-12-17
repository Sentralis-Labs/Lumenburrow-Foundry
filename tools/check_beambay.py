from source.beambay import boards,hatch,dormer,chimney,truss,gable,items,proxies
from source.mesh import faces
for fn in [boards,hatch,dormer,chimney,truss,gable]:
    faces.clear()
    fn()
    x,y,z,angle=items[fn][3]
    points=[(a+x,b+y,c+z) for f,col in faces for a,b,c in f]
    if fn in (boards,hatch):
        assert all(any(abs(a-s*2)<1e-6 and abs(b)<1e-6 and abs(c-.18)<1e-6 for a,b,c in points) for s in (-1,1))
    else:
        for side in ([1] if fn==dormer else [-1] if fn==chimney else [-1,1]):
            for a,b in [(0,3.38),(2*side,1.38)]:
                assert any(abs(px-a)<1e-6 and abs(pz-b)<1e-6 for px,py,pz in points)
for shape in proxies["hatch"]:
    x,h,d=shape["center"]
    w,v,l=shape["size"]
    assert abs(x+1.1)-w/2>=.43 or abs(d)-l/2>=.66
print("Verified matching floor edges, clear hatch and 45 degree roof profile")
