"""Compare approach and stone heights for a level path."""
from source.dunford import items,slab,apron
from source.mesh import faces
slab()
depth=max(y for face,_ in faces for x,y,z in face)*2
assert 0<.6-depth<.04
chain=[]
for fn in (slab,apron):
    w,h,d=items[fn][2]
    assert w>1.5
    for x,y,z,angle in items[fn][3]:
        assert x==0 and angle==0 and abs(h+z-.326)<1e-6
        chain.append((y-d/2,y+d/2))
chain.sort()
assert len(chain)==9
for a,b in zip(chain,chain[1:]):
    assert abs(a[1]-b[0])<1e-6
print("Two aprons and seven stepping stones share level collision")
