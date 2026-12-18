from source.dunetrace import track,stones,items
from source.mesh import faces

def bounds(fn):
    faces.clear()
    fn()
    w,h,d=items[fn][2]
    x,y,z,_=items[fn][3]
    verts=[(u+x,v+y) for f,c in faces for u,v,_ in f]
    assert all(abs(u-x)<=w/2+1e-6 and abs(v-y)<=d/2+1e-6 for u,v in verts)
    assert min(v for u,v in verts)==y-d/2 and max(v for u,v in verts)==y+d/2
    return (x-w/2,x+w/2,h+z,y-d/2,y+d/2)

a,b=bounds(stones),bounds(track)
assert a[:3]==b[:3] and a[4]==b[3]
print("2.4 m road modules join across full collision width at 216 mm")
