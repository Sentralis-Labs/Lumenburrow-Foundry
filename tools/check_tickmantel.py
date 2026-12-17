from source.tickmantel import items,facesets
from source.mesh import faces
for model in items:
    faces.clear()
    model()
    y,z,r=facesets[model.__name__]
    hands=[p for f,c in faces if c==16 for p in f if p[1]<y-.081*r]
    assert hands
    assert all(x*x+(h-z)**2 < (.721*r)**2 for x,d,h in hands)
    for u,v in [(-.459,.24),(.538,.407)]:
        assert any(abs(x-u*r)<.05*r and abs(h-z-v*r)<.05*r for x,d,h in hands)
print("Six pairs of clock hands clear of hour marks")
