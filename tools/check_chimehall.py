from source.chimehall import items,entry,lancet,roof
from source.mesh import faces
def verts(m):
    faces.clear()
    m()
    return [v for f,c in faces for v in f]
assert all(abs(y)>.71 or z>2.08 for x,y,z in verts(entry))
for m,pitch in [(roof,7.5),(lancet,2.5)]:
    xs=[p[0] for p in verts(m)]
    assert abs(max(xs)-min(xs)-pitch)<1e-6
print("1.42 m entry and three 2.5 m bays beneath one bell roof checked")
