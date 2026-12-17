from source.pinecourse import items,deck
from source.mesh import faces
for i,(m,(_,_,_,loc)) in enumerate(items.items()):
    faces.clear()
    m()
    assert loc==(-10+i*4,0,0,0)
    pts=[v for f,c in faces for v in f]
    assert all(abs(x)<=2.00001 for x,y,z in pts)
    for s in [-1,1]:
        assert any(abs(x-2*s)<1e-6 and abs(z-deck)<1e-6 for x,y,z in pts)
print("Matched deck and connector positions on all six spans")

from source.pinecourse import crawl,proxies
faces.clear()
crawl()
for f,c in faces:
    if min(y for x,y,z in f)<.20 and max(y for x,y,z in f)>-.20:
        assert max(z for x,y,z in f)<=.55 or min(z for x,y,z in f)>=1.62
for p in proxies["crawl"]:
    x,h,d=p["center"]
    w,b,t=p["size"]
    assert abs(d)-t/2>=.20 or h+b/2<=.55 or h-b/2>=1.62
print("Barrel crawl has a 400 mm wide 1070 mm high clear center on geometry and proxies")
