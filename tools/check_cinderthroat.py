from source.cinderthroat import throat
from source.mesh import faces
throat()
for pts,c in faces:
    if min(z for x,y,z in pts)<2.1:
        assert max(x for x,y,z in pts)<-.84 or min(x for x,y,z in pts)>.84
print("Clear 1.68 m wide path to 2.1 m through the tube.")
