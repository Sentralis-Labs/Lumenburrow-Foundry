"""Check the authored floor, end of stair run, ceiling and module lengths."""
from source.rushfen import items,piles,floor,stairs,reeds,lookout,thatch,proxies,route_height
from source.mesh import faces

def elevation(fn):
    return items[fn][3][2]

def extent(fn,axis):
    faces.clear()
    fn()
    xyz=[p[axis] for points,_ in faces for p in points]
    return round(max(xyz)-min(xyz),5)

assert extent(piles,2)==elevation(floor)==1
assert extent(floor,0)==extent(floor,1)==4
assert extent(floor,2)+elevation(floor)==extent(stairs,2)==1.2
assert extent(reeds,0)==extent(lookout,0)==2
assert extent(reeds,2)==extent(lookout,2)==2.4
assert abs(elevation(thatch)-1.2-2.4)<1e-6
assert abs(items[stairs][3][1]+extent(stairs,1)/2+2)<1e-6
last=4.416
for j,p in enumerate(proxies["stairs"]):
    z=p["center"][2]-items[stairs][3][1]
    assert abs(z+p["size"][2]/2-last)<1e-6
    last=z-p["size"][2]/2
    assert abs(p["size"][1]-.15*(j+1))<1e-6
assert abs(last-2)<1e-6 and 1.2+.9<route_height<3.6-.9
print("Deck, wall and stair joins aligned")
