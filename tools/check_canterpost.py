from source.canterpost import entry
from source.mesh import faces
entry()
for pts,c in faces:
    if min(z for x,y,z in pts)<3.25:
        assert max(x for x,y,z in pts)<-1.2 or min(x for x,y,z in pts)>1.2
print("Clear center span of 2.4 m up to 3.25 m.")
