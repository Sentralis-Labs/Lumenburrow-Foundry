from source.vinespan import items,span,incline,lookout
from source.mesh import faces
def seam(model,x):
    faces.clear()
    model()
    return [z+items[model][3][2] for f,c in faces for u,y,z in f if abs(u+items[model][3][0]-x)<1e-6 and .79<abs(y)<1.56]
for module,x in [(lookout,-3),(incline,3)]:
    assert any(abs(z-3.394)<1e-6 for z in seam(module,x))
    assert any(abs(z-3.394)<1e-6 for z in seam(span,x))
print("Checked both deck connections at elevation 3.394 m")
