from source.tidestrip import walk,bay,ramp,items,proxies
from source.mesh import faces

def edges(fn):
    faces.clear()
    fn()
    v=[(round(x,5),round(y,5),round(z,5)) for f,c in faces for x,y,z in f]
    return min(x for x,y,z in v),max(x for x,y,z in v),min(y for x,y,z in v),max(y for x,y,z in v),max(z for x,y,z in v if (fn!=ramp or abs(x)==1) and y==(-.75 if fn==bay else 1.5))

x0,x1,y0,y1,h=edges(walk)
assert h==.3
tiles=items[walk][3]
for a,b in zip(tiles,tiles[1:]):
    assert a[0]+x1==b[0]+x0
assert items[bay][3][1]+edges(bay)[2]==y1
assert edges(bay)[4]==h
assert items[ramp][3][1]+edges(ramp)[3]==y0
assert edges(ramp)[4]==h
for j,p in enumerate(proxies["ramp"]):
    assert round(p["center"][1]+p["size"][1]/2,5)==round((j+1)*.02,5)
print("Two deck joins, lookout and ramp landings, fifteen risers")
