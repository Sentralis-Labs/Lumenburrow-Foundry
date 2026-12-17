from source.thistleline import items
from source.mesh import faces
for model in items:
    faces.clear()
    model()
    ground={(round(x,3),round(abs(y),3)) for f,c in faces for x,y,z in f if z<1e-6}
    assert {y for x,y in ground}=={.517,.683}
    assert min(x for x,y in ground)<-1.24 and max(x for x,y in ground)>1.24
    for s in [-1,1]:
        assert {round(z,3) for f,c in faces for x,y,z in f if abs(x-s*2.2)<1e-6}=={.584,.718}
print("All six wheelsets span rails at ±0.60 m. Couplers meet at 0.651 m.")
