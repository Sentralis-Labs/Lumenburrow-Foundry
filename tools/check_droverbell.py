from source.droverbell import ledge,turn,ford,items
from source.mesh import faces
for model in (ledge,ford):
    faces.clear()
    model()
    pts=[(x,z) for f,c in faces for x,y,z in f if abs(z-.4725)<1e-6]
    assert max(x for x,z in pts)>1.48 and min(x for x,z in pts)<-1.48
assert abs(items[turn][3][0]-2.91/2-4.5)<1e-6
print("Matched dry center strip across ford at 0.4725 m")
