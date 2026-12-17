"""Follow the two opposed ramps through the hairpin."""
from source.stagfold import incline,items,proxies,retaining,lookout
from source.mesh import faces
incline()
def near(a,b):
    assert abs(a-b)<1e-5
h=0
for i,(x,y,z,r) in enumerate(items[incline][3]):
    near(x,2*i-1)
    near(r,i*180)
    near(z,h)
    direction=1-2*i
    edge=y-direction*1.5
    for step in proxies["incline"]:
        near(edge,y-direction*(step["center"][2]+.125))
        edge+=.25*direction
        h+=.05
        near(z+step["size"][1],h)
        near(.2*(1.5-step["center"][2]),step["size"][1]-.025)
    near(edge,(-.9,-3.9)[i])
near(items[retaining][2][1],.6)
near(items[lookout][3][1]+1,-3.9)
near(h,proxies["lookout"][0]["size"][1])
assert any(min(x for x,y,z in pts)==-1 and max(x for x,y,z in pts)==1 and
           all(abs(.2*y+.3-z)<.0001 for x,y,z in pts) for pts,_ in faces)
print("Two opposed 20 percent slopes and 24 contact steps meet 1.2 m platform")
