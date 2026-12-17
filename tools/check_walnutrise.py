"""Check stair spacing, closet fit and upper elbow."""
from source.walnutrise import items,flight,closet,proxies,landing,gallery
from source.mesh import faces
cursor=-4.2
for j,step in enumerate(proxies["flight"]):
    _,h,d=step["size"]
    _,v,z=step["center"]
    y=items[flight][3][1]-z
    assert abs(y-d/2-cursor)<1e-5
    assert abs(v+h/2-.18*(j+1))<1e-5
    cursor=y+d/2
assert abs(cursor)<1e-5
for key in ("landing","gallery"):
    box=proxies[key][0]
    assert abs(box["center"][1]+box["size"][1]/2-2.7)<1e-6
assert items[landing][3][0]+.8==items[gallery][3][0]-1.2
closet()
for pts,_ in faces:
    for x,y,z in pts:
        k=int((y+items[closet][3][1]+4.2+.00001)/.28)
        assert z<=.18*(k+1)-.148
print("Fifteen continuous treads. Closet fits below. Landing and gallery meet at 2.7 m")
