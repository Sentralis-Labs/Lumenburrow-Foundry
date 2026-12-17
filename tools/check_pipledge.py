"""Measure both approaches against 90 cm deck."""
from source.pipledge import wall,corner,cap,ramp,stair,items,proxies
from source.mesh import faces
def near(a,b):
    assert abs(a-b)<.00001,(a,b)
end=-1
for fn in (corner,wall,cap):
    w,h,d=proxies[fn.__name__][0]["size"]
    near(items[fn][3][0]-w/2,end)
    end+=w
    near(h,.9)
    near(d,2)
for fn,length in [(stair,1.8),(ramp,3)]:
    faces.clear()
    fn()
    start=-1-length
    for j,step in enumerate(proxies[fn.__name__]):
        w,h,d=step["size"]
        y=-step["center"][2]
        near(y+items[fn][3][1]-d/2,start)
        start+=d
        near(h,.9*(start+1+length)/length)
        if fn==stair:
            assert any(all(abs(z-h)<.00001 for x,v,z in pts)
                       and min(v for x,v,z in pts)<y<max(v for x,v,z in pts) for pts,c in faces)
        else:
            near(h-.3*(y+1.5),.025)
    near(start,-1)
faces.clear()
ramp()
for s in (-1,1):
    assert any(all(abs(z-.3*(y+1.5))<.00001 for x,y,z in pts)
               and min(x for x,y,z in pts)<s*.86<max(x for x,y,z in pts) for pts,c in faces)
print("All deck seams, six treads and eighteen incline boxes aligned")
