from source.arborbend import pair,gate,deck,lattice,items
from source.mesh import faces


def points(fn):
    faces.clear()
    fn()
    return [(round(x,6),round(y,6),round(z,6),c) for f,c in faces for x,y,z in f]


for fn in [deck,lattice]:
    pts=points(fn)
    for side in [-1,1]:
        assert max(side*y for x,y,z,c in pts)==1.5
    def edge(y):
        return sorted((x,z,c) for x,v,z,c in pts if v==y)
    assert edge(-1.5)==edge(1.5)
    ys=[y for x,y,z,r in items[fn][3]]
    assert ys==[-3,0,3]
    print(fn.__name__,"two matched joints")
posts=items[pair][3]+[items[gate][3]]
assert sorted(p[1] for p in posts)==[-4.5,-1.5,1.5,4.5]
for x in [-1.18,1.18]:
    beams=[z for u,y,z,c in points(lattice) if abs(u-x)<.08]
    for fn in [pair,gate]:
        support=[z for u,y,z,c in points(fn) if abs(u-x)<.27 and abs(y)<.12]
        assert min(beams)+items[lattice][3][0][2]==max(support)
        assert min(abs(u) for u,y,z,c in points(fn) if z<.21)>max(abs(u) for u,y,z,c in points(deck))
print("Eight roof contacts and deck clearance checked")
