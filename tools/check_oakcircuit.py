from source.oakcircuit import jury
from source.mesh import faces
jury()
for level in [.18,.36]:
    assert any(c==18 and min(x for x,y,z in f)<-1.42 and max(x for x,y,z in f)>1.42 and all(abs(z-level)<1e-6 for x,y,z in f) for f,c in faces)
print("Both seating platforms have the expected 180 mm rise")
