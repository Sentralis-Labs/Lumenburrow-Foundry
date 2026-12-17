from source.underflow import passage,rapids
from source.mesh import faces
ends=[]
for model in [passage,rapids]:
    faces.clear()
    model()
    pts=[v for f,c in faces for v in f]
    for sign in [-1,1]:
        edge=[(round(x,4),round(z,4)) for x,y,z in pts if abs(y-2*sign)<=.001]
        assert max(sign*y for x,y,z in pts)<=2.0001
        assert (1.523,.42) in edge and (2,.7865) in edge
        ends.append(set(edge))
assert all(e==ends[0] for e in ends)
print("Matched four directed ends at 4 m pitch and 0.42 m waterline.")