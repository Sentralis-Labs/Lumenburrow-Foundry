from source.heatworn import exchanger,elbow,cooler,items,level
from source.mesh import faces
def ports(f):
    faces.clear()
    f()
    x,y=items[f][-1][:2]
    return {(round(x+sum(p[0] for p in pts)/10,4),round(y+sum(p[1] for p in pts)/10,4)) for pts,c in faces if len(pts)==10 and abs(sum(p[2] for p in pts)/10-level)<1e-6}
assert ports(exchanger)&ports(elbow)=={(-2.178,1.423)}
assert ports(elbow)&ports(cooler)=={(-1.346,.591)}
print("Two registered joins for 384 mm pipe at 906 mm center height.")
