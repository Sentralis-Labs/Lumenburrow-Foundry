from source.bellrun import engine,ladder,basket,items
from source.mesh import faces
assembly=[]
for m in (engine,ladder,basket):
    faces.clear()
    m()
    placement=items[m][3]
    assembly.extend(tuple(v[i]+placement[i] for i in range(3)) for f,c in faces for v in f)
    if m==engine:
        assert any(abs(v[2]-items[ladder][3][2])<1e-6 for v in assembly)
xs,ys,zs=zip(*assembly)
assert max(map(abs,xs))<2.21 and max(zs)<4.49
assert min(ys)>-6.5 and max(ys)<5.65
print("Stowed truss and basket fit Turncall. Spare height",4.49-max(zs),"m. Outriggers stowed separately.")
