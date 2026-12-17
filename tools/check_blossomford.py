"""Check both ends and all eight step tops against the deck proxy."""
from source.blossomford import items,steps,proxies
from source.mesh import faces
steps()
deck=proxies["span"][0]
for _,y,_,yaw in items[steps][3]:
    forward=1 if yaw==0 else -1
    edge=y-forward*.76
    for j,shape in enumerate(proxies["steps"]):
        w,h,d=shape["size"]
        v=-shape["center"][2]
        assert abs(y+forward*(v-d/2)-edge)<1e-6
        edge+=forward*d
        for x in (-.701,-.181,.181,.701):
            assert any(all(abs(c-h)<.0002 for a,b,c in pts)
                and min(a for a,b,c in pts)<x<max(a for a,b,c in pts)
                and min(b for a,b,c in pts)<v<max(b for a,b,c in pts) for pts,_ in faces)
    assert abs(edge+forward*deck["size"][2]/2)<1e-6
    assert abs(h-deck["center"][1]-deck["size"][1]/2)<1e-6
print("Both stair joints matched. 32 tread samples checked.")
