"""Sample channel ends in world coordinates, including the bridge deck."""
from source.runstone import spill,ditch,culvert,crossing,items,proxies
from source.mesh import faces
def surface(x,y,z,shade):
    return any(c in shade and all(abs(Z-z)<1e-6 for X,Y,Z in pts) and min(X for X,Y,Z in pts)<x<max(X for X,Y,Z in pts) and min(Y for X,Y,Z in pts)-1e-6<=y<=max(Y for X,Y,Z in pts)+1e-6 for pts,c in faces)

last=-3
for key in (spill,ditch,culvert):
    faces.clear()
    key()
    X,Y,Z,r=items[key][-1]
    assert (X,Z,r)==(0,0,0) and Y-1==last
    for x in (-.832,-.5,-.168,.168,.5,.832):
        for y in (-1,1):
            assert surface(x,y,.128,{26})
    last=Y+1
faces.clear()
crossing()
deck=proxies["crossing"][0]
top=deck["center"][1]+deck["size"][1]/2
for i in range(15):
    for y in (-.481,0,.481):
        assert surface((i-7)*.2,y,top,{19,20})
print("36 drain edge samples and 45 bridge surface contacts verified.")
