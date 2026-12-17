from source.rushwing import items,skiff,slip,sail,deck
from source.mesh import faces
for m in [skiff,slip]:
    faces.clear()
    m()
    assert any(all(abs(z-deck)<1e-6 for x,y,z in f) and max(x for x,y,z in f)>.51 and min(x for x,y,z in f)<.6 for f,c in faces)
assert items[sail][3][2]==deck and abs(items[slip][3][1]+.89+.801)<1e-6
print("Reed boat and landing aligned to 468 mm")
