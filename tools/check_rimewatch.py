from source.rimewatch import gate
from source.mesh import faces
gate()
for face,c in faces:
    assert min(x for x,y,z in face)>=1.03 or max(x for x,y,z in face)<=-1.03 or min(z for x,y,z in face)>=2.36
print("Central 2.06 m wide by 2.36 m high passage clear")
