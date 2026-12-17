from source.pawlkeep import door,weight
from source.mesh import faces
door()
for pts,_ in faces:
    if min(z for x,y,z in pts)<2.2:
        assert max(x for x,y,z in pts)<-.91 or min(x for x,y,z in pts)>.91
faces.clear()
weight()
assert max((x*x+y*y)**.5 for pts,_ in faces for x,y,z in pts)<.27
print("Open gate clears 1.82 by 2.2 m. Keyed mass fits inside the pan.")
