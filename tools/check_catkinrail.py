from source.catkinrail import acorn,wing,hamper
from source.mesh import faces
for fn in (acorn,wing,hamper):
    faces.clear()
    fn()
    top=max(z for f,c in faces for x,y,z in f)
    assert abs(top-3.352)<1e-5,(fn,top)
    assert all(abs(x)<1.96 for f,c in faces for x,y,z in f)
print("Three interchangeable static cars on 4 m pitch with matching pulley height")
