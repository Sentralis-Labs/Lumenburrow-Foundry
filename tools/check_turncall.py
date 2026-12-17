from source.turncall import station,shutter,items
from source.mesh import faces
station()
for x in (-3,3):
    for f,c in faces:
        if min(v[1] for v in f)<-6.5 and min(v[2] for v in f)<4.49:
            assert min(v[0] for v in f)>x+2.21 or max(v[0] for v in f)<x-2.21
faces.clear()
shutter()
assert max(v[2] for f,c in faces for v in f)<4.5
assert items[shutter][3][0]==3
print("Twin 4.42 m clear widths and 4.49 m header clearance verified")
