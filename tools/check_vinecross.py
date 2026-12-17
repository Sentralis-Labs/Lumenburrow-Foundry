"""Validate contiguous surfaces along all turns and across bypass boundaries."""
from source.vinecross import items,platform,bypass,proxies
from source.mesh import faces
from math import sin,pi
platform()
def check(x,y):
    assert any(all(abs(z-.88)<1e-6 for _,_,z in pts) and min(X for X,Y,Z in pts)-1e-6<x<max(X for X,Y,Z in pts)+1e-6 and min(Y for X,Y,Z in pts)<=y<=max(Y for X,Y,Z in pts) for pts,c in faces)
for i in range(17):
    check(-1.6+.1*i,-.8)
    check(.011,-.8+.1*i)
    check(.1*i,.8)
for j in (-.46,0,.46):
    check(2.4,.8+j)
faces.clear()
bypass()
for i,p in enumerate(proxies["bypass"]):
    x,v,z=p["center"]
    w,h,d=p["size"]
    assert abs(v+.5*h-.88)<1e-6
    for t in (-1,1):
        X=x+t*w/2
        Y=.651*sin(pi*(X+1.2)/2.4)
        for sign in (-1,1):
            assert any(abs(a-X)<1e-6 and abs(b-Y-sign*.8)<1e-6 and abs(c-.88)<1e-6 for pts,k in faces for a,b,c in pts)
        assert abs(z+Y)+.3<d/2
assert abs(items[platform][-1][0]+2.4-(items[bypass][-1][0]-1.2))<1e-6
assert items[bypass][-1][1]==items[platform][-1][1]+.8
print("Three deck runs, junction seam and 12 curved sections verified.")
