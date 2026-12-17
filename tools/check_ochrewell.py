"""Check wall edges and measured door opening."""
from source.ochrewell import items,proxies
from source.mesh import faces
for fn,(_,_,_,loc) in items.items():
    faces.clear()
    fn()
    pts=[v for f,c in faces for v in f]
    assert abs(min(p[0] for p in pts)+1.5)<1e-6
    if fn.__name__=="corner":
        assert abs(max(p[1] for p in pts)-1.5)<1e-6
    else:
        assert abs(max(p[0] for p in pts)-1.5)<1e-6
    assert loc[0]%3==loc[1]%3==0
    if fn.__name__=="door":
        for f,c in faces:
            assert min(p[2] for p in f)>=2.27 or max(p[0] for p in f)<=-.8 or min(p[0] for p in f)>=.8
        for b in proxies["door"]:
            x,y,z=b["center"]
            w,h,d=b["size"]
            assert y-h/2>=2.27 or abs(x)-w/2>=.8
print("Verified 3 m grid seams and 1.60 m by 2.27 m door clearance")
