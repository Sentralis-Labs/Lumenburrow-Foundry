"""Validate all compact lane joins and ten-pin placement."""
from source.strikebay import items,proxies
from source.mesh import faces
for i,m in enumerate(list(items)[:3]):
    faces.clear()
    m()
    assert items[m][-1]==(-4+i*4,0,0,0)
    assert proxies[m.__name__][0]["size"][:2]==[4,.2]
    for end in [-2,2]:
        for lane in range(-5,6):
            y=lane*.109
            assert any(all(abs(p[2]-.2)<1e-6 for p in f)
                       and any(p[0]==end for p in f)
                       and min(p[1] for p in f)<y<max(p[1] for p in f)
                       for f,c in faces)
assert sum(c==23 and all(abs(p[2]-.2)<1e-6 for p in f) for f,c in faces)==10
print("Verified 66 deck edge samples and ten pins")
