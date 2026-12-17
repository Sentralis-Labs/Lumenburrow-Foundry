from source.reedspire import items,base,frame,steps,finial,eaves
from source.mesh import faces
def height(fn,paint=None):
    faces.clear()
    fn()
    return items[fn][3][2]+max(z for f,c in faces if paint is None or c==paint for x,y,z in f)
assert abs(height(base)-height(steps,7))<1e-6
for support,part,paint in [(base,frame,None),(frame,eaves,None),(eaves,finial,23)]:
    assert abs(height(support,paint)-items[part][3][2])<1e-6
print("Stair, floor, posts, roof and crown heights agree.")
