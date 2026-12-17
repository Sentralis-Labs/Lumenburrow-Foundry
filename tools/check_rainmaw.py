from source.rainmaw import items,bat,carp,collector,pipe,parapet
from source.mesh import faces
for i,spout in enumerate([bat,carp]):
    x,y,h,_=items[spout][3]
    a,b,z,_=items[parapet][3][i]
    assert x==a and y==b and abs(h-z-.66)<1e-6
    faces.clear()
    spout()
    assert max(abs(u) for f,c in faces for u,v,w in f if v>=-.286)<.312
    p,q,r,_=items[collector][3][i]
    assert p==x and abs(q-y+1.336)<.05 and r+.563<h
    faces.clear()
    pipe()
    assert r==max(w for f,c in faces for u,v,w in f)
print("Both scupper outlets align with the hoppers.")
