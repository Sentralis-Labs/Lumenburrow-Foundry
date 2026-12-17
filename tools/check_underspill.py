from source.underspill import sluice,proxies
from source.mesh import faces
sluice()
for pts,_ in faces:
    assert min(z for _,_,z in pts)>2.1 or min(x for x,_,_ in pts)>1 or max(x for x,_,_ in pts)<-1
for p in proxies["sluice"]:
    x,y,z=p["center"]
    w,h,d=p["size"]
    assert abs(x)-w/2>1 or y-h/2>2.1
print("Open gate clears 2.1 m height and 2 m width")
