from source.caneshade import ridge,items,screen,cane
from source.mesh import faces
for model in [ridge,screen]:
    faces.clear()
    model()
    pts=[p for f,c in faces for p in f]
    assert abs(max(x for x,y,z in pts)-min(x for x,y,z in pts)-3)<1e-6
    if model==ridge:
        assert max(z for x,y,z in pts)==items[cane][3][0][2]
print("3 m field pitch and planting depth checked")
