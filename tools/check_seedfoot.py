from source.seedfoot import items
from source.mesh import faces
for fn in items:
    faces.clear()
    fn()
    points={(x,y) for pts,_ in faces for x,y,z in pts if abs(z)<1e-6}
    assert len(points)>=4 and min(x for x,y in points)<0<max(x for x,y in points)
    print(fn.__name__,len(points),"ground vertices")
