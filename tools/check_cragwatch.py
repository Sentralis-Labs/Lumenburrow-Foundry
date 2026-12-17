"""Sweep the stretcher envelope straight through the rescue door."""
from source.cragwatch import items,porch,proxies,litter
from source.mesh import faces
litter()
width=max(abs(x) for pts,_ in faces for x,y,z in pts)*2
assert width<=items[litter][2][0]
half=width/2+.20
for p in proxies["porch"]:
    x,y,z=p["center"]
    w,h,d=p["size"]
    assert abs(x)-w/2>half or y-h/2>2
faces.clear()
porch()
for pts,_ in faces:
    assert min(z for _,_,z in pts)>2 or min(x for x,_,_ in pts)>half or max(x for x,_,_ in pts)<-half
print("Door mesh and proxies clear stretcher with 20 cm per side at two metres")
