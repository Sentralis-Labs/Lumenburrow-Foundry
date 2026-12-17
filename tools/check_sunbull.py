from source.sunbull import column,porch,mural,ceiling,items
from source.mesh import faces
for model,width,height in [(column,None,3.8),(porch,9,None),(mural,3,3.8),(ceiling,3,None)]:
    faces.clear()
    model()
    pts=[p for ring,c in faces for p in ring]
    if width:
        assert abs(max(x for x,y,z in pts)-min(x for x,y,z in pts)-width)<1e-6
    if height:
        assert abs(max(z for x,y,z in pts)-height)<1e-6
assert all(p[2]==items[porch][3][2]==3.8 for p in items[ceiling][3])
print("Hall pitch 3 m, lintel and roof datum 3.8 m")
