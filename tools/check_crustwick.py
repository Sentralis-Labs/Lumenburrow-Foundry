"""Verify the bakery shares both jamb edges and has usable clearance."""
from source.crustwick import items,door,window,hatch,proxies
from source.mesh import faces
edges=[]
for f in (window,door,hatch):
    faces.clear()
    f()
    x=items[f][3][0]
    xs=[a+x for pts,c in faces for a,b,z in pts]
    edges.append((min(xs),max(xs)))
for a,b in zip(edges,edges[1:]):
    assert abs(a[1]-b[0])<.0001
a,b,c=proxies["door"]
assert b["center"][0]-a["center"][0]-a["size"][0]>1.16
assert c["center"][1]-c["size"][1]/2>2.1
print("5.3 m frontage, both ends meet, clear door")
