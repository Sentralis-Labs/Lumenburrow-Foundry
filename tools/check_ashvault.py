from source.ashvault import cool
from source.mesh import faces
cool()
for f,c in faces:
    if min(x for x,y,z in f)<.79 and max(x for x,y,z in f)>-.79 and min(y for x,y,z in f)<.738:
        assert min(z for x,y,z in f)>2.31
print("Cooling bay checks clear width and height")
