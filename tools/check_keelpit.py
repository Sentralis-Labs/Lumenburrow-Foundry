from source.keelpit import wall,end,items,gate
from source.mesh import faces
wall()
assert max(abs(x) for f,c in faces for x,y,z in f)==1.5
assert max(abs(y) for f,c in faces for x,y,z in f)<.72
for side in [1,-1]:
    centers=[x for x,y,z,a in items[wall][3] if side*y>0]
    assert centers==list(range(-6,7,3))
faces.clear()
end()
assert abs(max(z for f,c in faces if c!=22 for x,y,z in f)-2.454)<1e-5
assert abs(items[end][3][0]+7.5-1.902)<1e-5
print("Ten 3 m wall runs surround a clear central width above 5.59 m. Stairs align at 2.454 m.")
