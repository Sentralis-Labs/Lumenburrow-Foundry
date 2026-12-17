"""Inspect both landings at full height."""
from source.twistfen import bridge,roots,proxies,items
from source.mesh import faces
w,h,d=items[bridge][2]
for _,y,_,yaw in items[roots][3]:
    assert abs(abs(y)-sum(k["size"][2] for k in proxies["roots"])/2-d/2)<1e-6
    assert (y<0)==(yaw==0)
assert abs(proxies["roots"][-1]["size"][1]-h)<1e-6
bridge()
for x in (-.36,-.12,.12,.36):
    assert any(all(abs(z-h)<1e-6 for a,b,z in pts) and min(a for a,b,z in pts)<x<max(a for a,b,z in pts) for pts,_ in faces)
print("Four walking strips align with both top steps.")
