from source.snareway import bridge,arch,items
from source.mesh import faces

bridge()
def edge(y):
    return sorted((x,z,c) for f,c in faces for x,v,z in f if v==y)
assert edge(-1.25) and edge(-1.25)==edge(1.25)
assert [p[1] for p in items[bridge][3]]==[-2.5,0,2.5]
floor=max(z for f,c in faces for x,y,z in f)
faces.clear()
arch()
for f,c in faces:
    xs=[x for x,y,z in f]
    assert min(xs)>1.19 or max(xs)<-1.19 or min(z for x,y,z in f)>floor+2
print("Two matched seams and two metres above the highest strand")
