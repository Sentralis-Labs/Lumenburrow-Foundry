from source.branchpin import straight,curve,items
from source.mesh import faces
from math import sin,cos,pi
def tips(model):
    faces.clear()
    model()
    return {(round(x,5),round(y,5)) for f,c in faces if c==19 for x,y,z in f if abs(z-.24)<1e-6}
a,b=tips(straight),tips(curve)
end=items[straight][3][0]+4.4
assert abs(items[curve][3][0]-end)<1e-6
for u in [-.667,-.533,.533,.667]:
    assert (4.4,u) in a and (0,u) in b
    t=pi/6
    assert (round((12-u)*sin(t),5),round(12-(12-u)*cos(t),5)) in b
assert len(b)==52
print("Rail head corners join on both sides. Exit turn is 30 degrees at radius 12 m.")
