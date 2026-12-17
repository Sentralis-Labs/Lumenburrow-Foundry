"""Match local contact planes in the assembled rotunda."""
from source.astralock import platform,base,dome,slit,items
from source.mesh import faces
def planes(fn):
    faces.clear()
    fn()
    x,y,z,yaw=items[fn][3]
    assert x==y==yaw==0
    levels=[h+z for pts,_ in faces for _,_,h in pts]
    return min(levels),max(levels)
assert abs(planes(platform)[1]-planes(base)[0])<1e-6
for part in (dome,slit):
    assert abs(planes(base)[1]-planes(part)[0])<1e-6
print("Post tops, azimuth ring and shell contact planes match")
