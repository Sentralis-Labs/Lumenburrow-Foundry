"""Inspect all tread heights, three paving lanes and the final joint."""
from source.flintwatch import stair,landing,items,proxies
from source.mesh import faces
stair()
p=-3.872
for j,shape in enumerate(proxies["stair"]):
    w,h,d=shape["size"]
    y=-shape["center"][2]
    assert abs(y+items[stair][3][1]-d*.5-p)<1e-6
    assert abs(h-.157*(j+1))<1e-6
    p+=d
    for x in (-.608,0,.608):
        assert any(all(abs(z-h)<1e-6 for a,b,z in pts) and
                   min(a for a,b,z in pts)<x<max(a for a,b,z in pts) and
                   min(b for a,b,z in pts)<y<max(b for a,b,z in pts)
                   for pts,c in faces)
assert abs(h-items[landing][2][1])<1e-6
assert abs(p+items[landing][2][2]/2)<1e-6
print("24 contacts and a continuous 1.256 m landing")
