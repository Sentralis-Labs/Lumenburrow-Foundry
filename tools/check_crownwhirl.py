from source.crownwhirl import items,deck,drum,canopy
from source.mesh import faces
from math import hypot,pi,cos,sin,dist


def extent(fn):
    faces.clear()
    fn()
    pts=[(x,y,z+items[fn][3][2]) for f,c in faces for x,y,z in f]
    return min(z for x,y,z in pts),max(z for x,y,z in pts),max(hypot(x,y) for x,y,z in pts)


_,floor,_=extent(deck)
bottom,top,r=extent(drum)
ceiling,_,_=extent(canopy)
assert abs(floor-bottom)<1e-6 and abs(top-ceiling)<1e-6
assert abs(ceiling-floor-2.65)<1e-6
centers=[(2.84*cos(i*pi/3),2.84*sin(i*pi/3)) for i in range(6)]
for i,p in enumerate(centers):
    assert r+1.25<hypot(*p)<4.32*cos(pi/24)-1.25
    assert all(dist(p,q)>2.5 for q in centers[:i])
print("Clearance checked for six Giltstride envelopes on the pavilion deck")
