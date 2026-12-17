from source.bellmoor import drum,boarding,items
from source.mesh import faces
drum()
a=max(z for pts,c in faces for x,y,z in pts)
faces.clear()
boarding()
b=max(z for pts,c in faces if c==26 for x,y,z in pts)+items[boarding][3][2]
assert abs(a-b)<.00001 and abs(a-1.22)<.00001
print("Drum, bridge surface and ferry deck height",a)