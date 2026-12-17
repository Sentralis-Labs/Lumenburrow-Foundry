from source.ashmend import items
from source.mesh import faces
for i,(model,(_,_,_,placement)) in enumerate(items.items()):
    assert placement==(-7.5+3*i,0,0,0)
    faces.clear()
    model()
    points=[v for f,c in faces for v in f]
    assert all(abs(x)<=1.5 for x,y,z in points)
    for s in [-1,1]:
        assert any(s*x>1.49 and y>.8 and abs(z-3)<1e-6 for x,y,z in points)
print("Continuous 18 m curtain route at 3 m elevation")
