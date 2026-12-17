"""Deck contact, shore and mooring registration."""
from source.brinehook import items, proxies, pier, boat, line, catch, coil, trap, nets
from source.mesh import faces

pier()
deck = proxies["pier"][0]
assert deck["size"][::2] == [2,2]
level = deck["center"][1]+deck["size"][1]*.5
assert abs(level-.9)<1e-5
assert sum(all(abs(p[2]-level)<1e-5 for p in face) for face,c in faces)==10
assert min(y for x,y,z,a in items[pier][3])-1 == -2
for piece in (nets,catch,trap,coil):
    assert abs(items[piece][3][2]-level)<1e-5
x,y,z,_ = items[boat][3]
u,v,w = line[1]
assert any(abs(x+u-(px+post["center"][0]))<.002 and
           abs(y+v-(py-post["center"][2]))<.002 and
           1.034 < z+w-pz < 1.24
           for px,py,pz,yaw in items[pier][3]
           for post in proxies["pier"][1:])
print("Connect a 0.9 m shore at Y -2. Deck and mooring aligned.")
