"""Audit actual mesh widths, seam coordinates and proxy spans before export."""
from source.flintbend import items,ramp,stair,landing,lookout,proxies
from source.mesh import faces

for fn,width in ((landing,4),(lookout,4),(ramp,2),(stair,2)):
    faces.clear()
    fn()
    x,y,z,yaw=items[fn][3]
    assert z==yaw==0
    xs=[x+p[0] for pts,_ in faces for p in pts]
    ys=[y+p[1] for pts,_ in faces for p in pts]
    assert abs(min(xs)-x+width/2)<1e-6 and abs(max(xs)-x-width/2)<1e-6
    assert abs(min(ys)-y+1)<1e-6 and abs(max(ys)-y-1)<1e-6
    assert (min(ys),max(ys)) in ((-3,-1),(-1,1),(1,3))
    cursor=-1
    for p in proxies[fn.__name__]:
        w,h,d=p["size"]
        if w!=width:
            continue
        center=-p["center"][2]
        assert abs(center-d/2-cursor)<1e-6
        cursor=center+d/2
    assert abs(cursor-1)<1e-6
print("Flagstone, steps and landing spans verified")
