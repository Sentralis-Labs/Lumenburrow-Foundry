from source.stillpetal import still,cooler,separator,items,outlet
from source.mesh import faces
def ends(fn,height,side):
    faces.clear()
    fn()
    x,y,*_=items[fn][-1]
    points=[(x+sum(p[0] for p in pts)/len(pts), y+sum(p[1] for p in pts)/len(pts)) for pts,c in faces if len(pts)==8 and abs(sum(p[2] for p in pts)/8-height)<1e-6 and max(p[0] for p in pts)-min(p[0] for p in pts)<1e-7]
    return side(points)
for a,b,h in [(still,cooler,outlet),(cooler,separator,.796)]:
    x,y=ends(a,h,max)
    u,v=ends(b,h,min)
    assert abs(x-u)+abs(y-v)<1e-6
print("Matched both pairs of pipe centers on the staged equipment.")
