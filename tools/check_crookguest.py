from source.crookguest import planks,door,lights,items,route_height
from source.mesh import faces

planks()
tiles=items[planks][3]
assert len(set((x,y) for x,y,z,a in tiles))==9
assert {x for x,y,z,a in tiles}=={y for x,y,z,a in tiles}=={-3,0,3}
for axis in (0,1):
    def edge(s):
        return sorted((round(p[1-axis],5),round(p[2],5),c) for f,c in faces for p in f if abs(p[axis]-1.5*s)<1e-6)
    assert edge(1) and edge(1)==edge(-1)
top=max(p[2] for f,c in faces for p in f)
assert abs(top-.192)<1e-6 and route_height-.9>top
for fn in [door,lights]:
    faces.clear()
    fn()
    assert items[fn][3][2]==.192
    for f,c in faces:
        xs=[x for x,y,z in f]
        assert max(xs)<-.425 or min(xs)>.425 or min(z for x,y,z in f)>2.15
print("Nine floor panels, level sockets, door and chandelier clearance")
