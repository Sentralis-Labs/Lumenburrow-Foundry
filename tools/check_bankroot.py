from source.bankroot import entry,aisle,hanging,items
from source.mesh import faces
edges=[]
for fn in [entry,aisle]:
    faces.clear()
    fn()
    for f,c in faces:
        xs=[x for x,y,z in f]
        zs=[z for x,y,z in f]
        assert min(xs)>1.3 or max(xs)<-1.3 or max(zs)<=.262001 or min(zs)>2.26
    for sign in [-1,1]:
        pts=sorted((round(x,5),round(z,5),c) for f,c in faces if max(p[2] for p in f)<.27 and max(abs(p[0]) for p in f)<=1.8 for x,y,z in f if abs(y-sign*1.5)<1e-6 and z<.27 and abs(x)<=1.8)
        edges.append(pts)
assert max(z for x,z,c in edges[0])==.262 and min(x for x,z,c in edges[0])==-1.8 and max(x for x,z,c in edges[0])==1.8
assert edges[0] and all(e==edges[0] for e in edges), edges
assert sorted([items[entry][3][1]]+[p[1] for p in items[aisle][3]])==[-3,0,3]
beams=[(x,y,z) for f,c in faces for x,y,z in f if abs(abs(x)-1.595)<1e-6 and z>2.5]
faces.clear()
hanging()
u,v,h,a=items[hanging][3]
assert a==90 and v==3
assert min(abs(u-y) for f,c in faces for x,y,z in f)>.55
for s in [-1,1]:
    assert any(abs(y-s*.867)<.08 and abs(z-(h+1.352))<1e-5 for x,y,z in beams)
print("Two matched floor joins, shelf supports and aisle clearance")
