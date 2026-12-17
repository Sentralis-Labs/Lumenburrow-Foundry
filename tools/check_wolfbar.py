"""Check open position for the central gate passage."""
from source.wolfbar import arch,gate,items
from source.mesh import faces
for fn in (arch,gate):
    faces.clear()
    fn()
    h=items[fn][3][2]
    for pts,_ in faces:
        assert min(x for x,_,_ in pts)>1 or max(x for x,_,_ in pts)<-1 or min(z+h for _,_,z in pts)>2.3
assert items[gate][3][2]>=2.3
print("Raised portal leaves two metre width and 2.3 metre headroom")
