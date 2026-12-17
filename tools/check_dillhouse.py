from source.dillhouse import bench,slicer,items
from source.mesh import faces
bench()
top=max(z for f,c in faces if c==20 for x,y,z in f)
rim=max(x for f,c in faces if c==30 for x,y,z in f)
faces.clear()
slicer()
x,y,z,a=items[slicer][3]
assert a==90 and abs(z-top)<.00001
for f,c in faces:
    for u,v,w in f:
        assert rim<x-v<1.1835 and -.586<y-items[bench][3][1]+u<.4775
print("Rotated slicing board rests on the clear portion of the worktop")
