from source.wellveil import bath,ladder,aqueduct,items
from source.mesh import faces
def vertices(m,paint=None):
    faces.clear()
    m()
    return [v for f,c in faces if paint==None or c==paint for v in f]
water=max(v[2] for v in vertices(bath,24))
jet=vertices(aqueduct,25)
assert abs(min(z for x,y,z in jet)-water)<1e-6
assert max(abs(y+items[aqueduct][3][1]) for x,y,z in jet if abs(z-water)<1e-6)<1.8
rim=max(v[2] for v in vertices(bath))
assert abs(min(v[2] for v in vertices(ladder) if abs(v[2]-1.003)<.001)-rim)<1e-6
assert 1.91>2.11-.47+.1 and 2.11+.475-.1>2.364
print("Outlet meets water at",water,"ladder crosses rim at",rim)
