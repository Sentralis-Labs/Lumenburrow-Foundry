"""Check floor, cage and head beam continuity on the shaft axis."""
from source.underhaul import deck,cage,chain,beam,items,proxies
from source.mesh import faces
for a,b in ((deck,cage),(cage,chain),(chain,beam)):
    faces.clear()
    a()
    h=max(z for pts,c in faces if min(p[0] for p in pts)<1.18 and max(p[0] for p in pts)>-1.18 for x,y,z in pts)
    print(a.__name__,h,items[a][3][2]+h,items[b][3][2])
    assert abs(items[a][3][2]+h-items[b][3][2])<.01
left,right,back,roof=proxies["cage"]
assert right["center"][0]-left["center"][0]-left["size"][0]>2
assert roof["center"][1]-roof["size"][1]/2>2.39
print("2 m cage opening and 2.4 m head clearance")
