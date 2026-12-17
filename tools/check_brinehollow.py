from source.mesh import faces
from source.brinehollow import pan
pan()
for axis,pitch in enumerate([3.2,2.4]):
    edges=[{(round(v[1-axis],4),round(v[2],4)) for f,c in faces for v in f if abs(s*v[axis]-pitch/2)<1e-5} for s in [-1,1]]
    assert edges[0] and edges[0]==edges[1]
print("Matched both pan edge profiles on 3.2 by 2.4 m repeats.")