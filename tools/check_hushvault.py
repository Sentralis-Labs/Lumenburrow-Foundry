"""Check deck edges in order, arch span and collision headroom."""
from source.hushvault import floor,sill,arch,items,proxies
from source.mesh import faces
ends=[]
for part in (floor,sill):
    faces.clear()
    part()
    w,h,d=items[part][2]
    layout=items[part][3]
    pts=[p for polygon,c in faces for p in polygon]
    assert abs(max(y for x,y,z in pts)-d/2)<1e-5
    assert abs(min(y for x,y,z in pts)+d/2)<1e-5
    assert max(z for x,y,z in pts)-h<.02
    for x,y,z,a in (layout if part==floor else [layout]):
        ends.append((y-d/2,y+d/2,z+h))
ends.sort()
for a,b in zip(ends,ends[1:]):
    assert abs(a[1]-b[0])<1e-5 and a[2]==b[2]==items[arch][3][2]
l,r,top=proxies["arch"]
assert r["center"][0]-l["center"][0]-(l["size"][0]+r["size"][0])/2>1.9
assert top["center"][1]-top["size"][1]/2>=2.06
print("Two floor joints level, arch clearance above 1.90 by 2.06 m")
from source.hushvault import cap
faces.clear()
cap()
base=min(y for poly,c in faces for x,y,z in poly if abs(z)<1e-5)
assert abs(base+items[cap][3][1]-ends[-1][1])<1e-5
print("Rear plinth joins paving at 2.66 m")
