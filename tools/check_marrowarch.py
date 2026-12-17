"""Check step heights and deck coverage through the gate."""
from source.marrowarch import vault,gate,ramp,proxies,items
from source.mesh import faces
ramp()
for p in proxies["ramp"]:
    _,_,z=p["center"]
    _,h,d=p["size"]
    for s in (-1,1):
        assert any(abs(x-s)<1e-6 and abs(y+z-d/2)<1e-6 and abs(v-h)<1e-6 for pts,_ in faces for x,y,v in pts)
faces.clear()
vault()
last=items[ramp][-1][1]+1
for x,y,z,r in items[vault][-1]:
    assert y-1==last and x==z==r==0
    last+=2
    for side in (-1,1):
        assert any(abs(b-side)<1e-6 and abs(c-h)<1e-6 for pts,_ in faces for a,b,c in pts)
bar=proxies["gate"][-1]
assert bar["center"][1]-bar["size"][1]/2-h>=1.95
print("Ramp samples, both 2 m bays and raised door clearance checked.")
