from source.tollstone import crown,rut,gate,items
from source.mesh import faces
edges=[]
for fn in [crown,rut]:
    faces.clear()
    fn()
    for sign in [-1,1]:
        assert max(sign*y for f,c in faces for x,y,z in f)==2
        edges.append(sorted((round(x,6),round(z,6),c) for f,c in faces for x,y,z in f if abs(y-2*sign)<1e-6))
assert all(e==edges[0] for e in edges)
assert sorted(p[1] for fn in [crown,rut] for p in items[fn][3])==[-8,-4,0,4,8]
faces.clear()
gate()
for f,c in faces:
    xs=[x for x,y,z in f]
    assert min(xs)>=2 or max(xs)<=-2 or min(z for x,y,z in f)>3.5
print("Four matched crown to rut joins. Four metre clear road below the impost.")
