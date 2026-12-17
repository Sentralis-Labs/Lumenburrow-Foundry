from source.galeperch import landing,stairs,items,proxies
from source.mesh import faces

def points(fn):
    faces.clear()
    fn()
    x0,y0,z0,_=items[fn][3]
    return [(round(x+x0,5),round(y+y0,5),round(z+z0,5)) for f,c in faces for x,y,z in f if c in (18,19)]

deck=points(landing)
steps=points(stairs)
assert max(y for x,y,z in steps)==min(y for x,y,z in deck)
assert max(z for x,y,z in steps)==max(z for x,y,z in deck)==.816
assert {z for x,y,z in steps if z>0}=={round(p['size'][1],5) for p in proxies['stairs']}
print("Six 136 mm rises join the 816 mm landing without a gap")
