from source.briarjaw import arch,bridge,items
from source.mesh import faces

bridge()
z=max(z for f,c in faces if c in (18,19) for x,y,z in f)
assert abs(items[arch][3][2]-z)<1e-6
for f,c in faces:
    if c in [23,26]:
        assert min(abs(x) for x,y,z in f)>.9
pads=[(x,y) for f,c in faces if c==25 for x,y,v in f if abs(v-z)<1e-6]
assert items[arch][3][:2]==items[bridge][3][1][:2]
faces.clear()
arch()
for f,c in faces:
    for x,y,v in f:
        if v==0:
            assert min(abs(u) for u,t in pads)<=abs(x)<=max(abs(u) for u,t in pads)
            assert abs(y)<=max(t for u,t in pads)
    if min(z for x,y,z in f)<2:
        assert min(x for x,y,z in f)>.9 or max(x for x,y,z in f)<-.9
print("Arch rests on the deck, hanging drops and ribs outside the 1.8 by 2 m corridor")
