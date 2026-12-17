from source.hourspire import drum,gallery,posts,roof,vane,items
from source.mesh import faces
top=0
for part in [drum,gallery,posts,roof,vane]:
    faces.clear()
    part()
    zs=[v[2]+items[part][3][2] for f,c in faces for v in f]
    assert abs(min(zs)-top)<.00001,(part,min(zs),top)
    top=max(zs) if part!=gallery else 4+max(v[2] for f,c in faces if c==19 for v in f)
print("Tower stack verified through vane at",top)
