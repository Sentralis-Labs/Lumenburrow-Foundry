"""Check rotated exits and central turning clearance on the salt flat."""
from source.haliteway import proxies,directions,ports,items
from source.mesh import faces
layout={}
for fn,(_,_,floor,poses) in items.items():
    assert floor==(4,.19,4)
    faces.clear()
    fn()
    exits=[directions[k] for k in ports[fn.__name__]]
    for a,b in exits:
        def edge(f):
            return [round(x*b+y*a,4) for x,y,z in f if abs(a*x+b*y-2)<1e-6]
        assert any(sorted(edge(f))==[-1,1] and all(abs(z-.19)<1e-6 for x,y,z in f) for f,c in faces)
        for s in [-1,1]:
            assert any(len(edge(f))==2 and abs(sum(edge(f))/2-s*.606)<1e-5 and all(abs(z-.194)<1e-6 for x,y,z in f) for f,c in faces)
    for shape in proxies[fn.__name__][1:]:
        x,h,d=shape["center"]
        w,dy,depth=shape["size"]
        for a,b in exits:
            assert a*x-b*d+w/2<-.85 or abs(b*x+a*d)-w/2>.85
    for f,c in faces:
        assert all(max(abs(x),abs(y))<=2.00001 for x,y,z in f)
        if max(v[2] for v in f)>.24:
            for a,b in exits:
                assert min(x*a+y*b for x,y,z in f)<=2
                assert max(x*a+y*b for x,y,z in f)<-.85 or min(x*b+y*a for x,y,z in f)>.85 or max(x*b+y*a for x,y,z in f)<-.85
    for x,y,z,angle in poses if isinstance(poses,list) else [poses]:
        assert (x,y) not in layout
        world=set()
        for a,b in exits:
            for turn in range(angle//90):a,b=-b,a
            world.add((a,b))
        layout[x,y]=world
joins=0
for (x,y),exits in layout.items():
    for a,b in exits:
        if (x+4*a,y+4*b) not in layout:
            assert (x,y,a,b)==(8,2,1,0)
            continue
        assert (-a,-b) in layout[x+4*a,y+4*b]
        joins+=1
assert joins==20
print("Ten road joins with continuous ruts and clear central turning areas")
