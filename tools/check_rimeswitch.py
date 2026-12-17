"""Inspect every switchback tread, both joins and vertical increments."""
from source.rimeswitch import proxies,stairs
from source.mesh import faces
stairs()
for i,p in enumerate(proxies["stairs"][:-1]):
    x,_,z=p["center"]
    w,h,d=p["size"]
    assert abs(h-.157*(i+1))<1e-6
    if i in (5,6):
        assert abs(-z+d/2-.282)<1e-6
    for offset in (-.495,0,.495):
        assert any(all(abs(c-h)<.001 for a,b,c in pts) and min(a for a,b,c in pts)<x+offset<max(a for a,b,c in pts) and min(b for a,b,c in pts)<-z<max(b for a,b,c in pts) for pts,_ in faces)
print("36 contact samples and both landing joins checked.")
