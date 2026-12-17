from source.beamcroft import run,floor
from source.mesh import faces
for m in (floor,run):
    faces.clear()
    m()
    ends=[{(round(x,5),round(z,5)) for f,c in faces for x,y,z in f if abs(y*s-1.6)<.0001} for s in (-1,1)]
    assert ends[0] and ends[0]==ends[1]
    assert max(abs(y) for f,c in faces for x,y,z in f)<=1.60001
print("Matched 3.2 m purlin and floor ends.")