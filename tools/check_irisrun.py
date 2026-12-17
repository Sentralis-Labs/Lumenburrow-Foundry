"""Measure the plank run and both shore transitions."""
from source.irisrun import bridge,landing,proxies,items,height
from source.mesh import faces
bridge()
ys=[y for pts,_ in faces for _,y,_ in pts]
assert min(ys)==-2 and max(ys)==2
for x,y,z,angle in items[landing][3]:
    assert abs(abs(y)-items[landing][2][2]/2-2)<1e-6
    assert abs(items[landing][2][1]-height(2))<1e-6
cursor=-2
previous=height(-2)
for p in proxies["bridge"]:
    _,h,z=p["center"]
    w,t,d=p["size"]
    assert abs(cursor-(z-d/2))<1e-6 and w==2
    assert abs(h+t/2-previous)<.107
    previous=h+t/2
    cursor=z+d/2
assert cursor==2 and abs(previous-height(2))<.061
print("Four metre bridge and stepped collision spans checked")
