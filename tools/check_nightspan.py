"""Test actual deck edges and proxy coverage across the demo."""
from source.nightspan import items,proxies,route,route_height
from source.mesh import faces

edges={"court":"WENS","elbow":"WN","path":"WE","crossing":"WE","stairs":"WE","breach":"W"}
floor=[]
for fn,(_,_,_,(x,y,z,yaw)) in items.items():
    k=fn.__name__
    faces.clear()
    fn()
    for side in edges[k]:
        axis=int(side in "NS")
        edge=2 if side in "EN" else -2
        h=1.55 if side=="E" and k=="stairs" else .5
        spans=[]
        for f,c in faces:
            line=[v[1-axis] for v in f if abs(v[axis]-edge)<1e-6 and abs(v[2]-h)<1e-6]
            if len(line)>=2:
                spans.append((min(line),max(line)))
        end=-1
        for a,b in sorted(spans):
            if a<=end+1e-6:
                end=max(end,b)
        assert end>=.999999,(k,side,spans)
    if k in ("path","crossing","court"):
        assert y==z==yaw==0
        for box in proxies[k]:
            (cx,cy,cz),(w,h,d)=box["center"],box["size"]
            if abs(cz)-d/2<.30:
                assert abs(cy+h/2-.5)<1e-6 and d>=.6
                floor.append((x+cx-w/2,x+cx+w/2))
floor.sort()
assert floor[0][0]<=route[0][0] and floor[-1][1]>=route[1][0]
assert len(floor)==3 and all(abs(a[1]-b[0])<1e-6 for a,b in zip(floor,floor[1:]))
assert .9<route_height-.5<.92
print("Verified 13 two-metre connectors and continuous floor proxies")
