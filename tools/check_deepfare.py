from source.deepfare import items,coach,station,tower,track
from source.mesh import faces
coach()
width=max(abs(x) for pts,_ in faces for x,y,z in pts)
top=max(z for pts,_ in faces for x,y,z in pts)+items[coach][-1][2]
faces.clear()
track()
assert abs(max(z for pts,_ in faces for x,y,z in pts)-.35)<1e-6
for fn in (station,tower):
    faces.clear()
    fn()
    origin=items[station][-1][0] if fn==station else 0
    for pts,_ in faces:
        if min(z for x,y,z in pts)<top+.05:
            assert max(x+origin for x,y,z in pts)<-width-.05 or min(x+origin for x,y,z in pts)>width+.05
print("Passenger car clears platform and idler support by at least 50 mm.")
