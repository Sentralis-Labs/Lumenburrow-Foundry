from source.rootbank import walk
from source.mesh import faces
walk()
for f,c in faces:
    assert min(x for x,y,z in f)>.47 or max(x for x,y,z in f)<-.47 or min(z for x,y,z in f)>2.2
print("Center corridor clear through grass arcade")
