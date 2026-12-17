"""Check river approach alignment and arch opening."""
from source.rushford import curve,fork,ford,bridge,items,proxies,gate
from source.mesh import faces
def near(x,y):
    assert abs(x-y)<.00001,(x,y)
x=-4.5
for fn in (curve,fork,ford,bridge):
    faces.clear()
    fn()
    dx=items[fn][3][0]
    if fn in (curve,fork):
        length,h,_=items[fn][2]
        near(x,dx-length/2)
        near(.12,h)
        x+=length
    else:
        for j,b in enumerate(proxies[fn.__name__]):
            w,h,d=b["size"]
            near(x,dx+b["center"][0]-w/2)
            near(h,.12 if fn==ford else .12+.058*j)
            x+=w
    if fn!=curve:
        assert any(all(abs(z-.12)<.00001 for u,v,z in pts)
                   and min(dx+u for u,v,z in pts)<dx-(1 if fn!=fork else 0)<max(dx+u for u,v,z in pts)
                   for pts,_ in faces)
faces.clear()
gate()
for pts,_ in faces:
    assert min(x for x,y,z in pts)>.7 or max(x for x,y,z in pts)<-.7 or min(z for x,y,z in pts)>2.06
print("Three path seams, five ford rows, eight ramp treads and 1.4 m passage")
