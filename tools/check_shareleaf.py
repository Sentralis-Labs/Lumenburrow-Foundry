from source.shareleaf import bed
from source.mesh import faces
bed()
for face,col in faces:
    if min(p[2] for p in face)<.74-1e-5:
        assert min(p[0] for p in face)>.98 or max(p[0] for p in face)<-.98
print("Bed has clear central space 1.96 m wide and .74 m high below the tray.")
