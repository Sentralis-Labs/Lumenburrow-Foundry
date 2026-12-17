"""Match 84 cm channels at a 41 cm waterline on both banks of each join."""
from source.brinepear import sluice,screen,trough,elbow,pool,items
from source.mesh import faces
def edge(fn,axis,where):
    faces.clear()
    fn()
    offsets=items[fn][3]
    pts=[p[1-axis]+offsets[1-axis] for points,c in faces if c==27 for p in points
         if abs(p[2]-.41)<1e-6 and abs(p[axis]+offsets[axis]-where)<1e-6]
    assert abs(min(pts)-.78)<1e-6 and abs(max(pts)-1.62)<1e-6,fn
for a,b,axis,where in [(sluice,screen,0,-3),(screen,trough,0,-1.8),(trough,elbow,0,.6),(elbow,pool,1,.6)]:
    for fn in (a,b):
        edge(fn,axis,where)
print("All four water joints aligned")
