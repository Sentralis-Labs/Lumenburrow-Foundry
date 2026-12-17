from source.shellstead import items,pilgrim,saddle,landing,tent,lookout,baluster
from source.mesh import faces
def verts(m):
    faces.clear()
    m()
    return [v for f,c in faces for v in f]
assert max(z for x,y,z in verts(pilgrim))<landing-.151
assert abs(max(z for x,y,z in verts(saddle))+items[saddle][3][2]-landing)<1e-6
for m in (tent,lookout,baluster):
    p=items[m][3]
    for a,b,h,r in p if isinstance(p,list) else [p]:
        assert h==landing
        assert all(.489<abs(a+x)<2.33 and abs(b+y)<1.83 for x,y,z in verts(m))
print("Saddle height, shell clearance and fixture footprints checked")
