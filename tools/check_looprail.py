from source.looprail import car,platform,items,slider
from source.mesh import faces
def verts(m,c):
    faces.clear()
    m()
    return [v for f,p in faces if p==c for v in f]
floor=max(z for x,y,z in verts(car,19) if z<1.4)
p=verts(platform,18)
edge=max(y for x,y,z in p)+items[platform][3][1][1]
gap=min(y for x,y,z in verts(car,17) if z<1)-edge
assert .05<gap<.055 and abs(floor-max(z for x,y,z in p))<1e-6
wall=verts(car,20)
assert all(abs(x)>=.84999 for x,y,z in wall if z<3 and y<0)
assert min(z for x,y,z in wall if z>3 and y<0)-floor>1.95
assert min(x for x,y,z in verts(slider,22))+items[slider][3][0]>.85
print("Level platform at",floor,"boarding gap",round(gap,4),"open door width 1.70 m")
