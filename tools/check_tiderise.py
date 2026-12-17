"""Measure the lit stair run and both edge joints."""
from source.tiderise import items,stairs,proxies,edge
from source.mesh import faces
stairs()
p=-3.52
for i,box in enumerate(proxies["stairs"][:7]):
    w,h,d=box["size"]
    y=-box["center"][2]
    assert abs(y-2.26-d/2-p)<.00001
    p+=d
    assert abs(h-.16*(i+1))<.00001
    for x in (-.488,.488):
        assert any(all(abs(z-h)<.0001 for u,v,z in pts)
                   and min(u for u,v,z in pts)<x<max(u for u,v,z in pts)
                   and min(v for u,v,z in pts)<y<max(v for u,v,z in pts) for pts,c in faces)
a,b,c=items[edge][2]
assert abs(p+c/2)<.00001 and abs(h-b)<.00001
assert [r[0] for r in items[edge][3]]==[-a,0,a]
print("Seven even rises join three level quay blocks")
