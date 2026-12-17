from source.ebbcut import items,water
from source.mesh import faces
for i,(m,(_,_,_,loc)) in enumerate(items.items()):
    faces.clear()
    m()
    assert loc==(-10+4*i,0,0,90)
    for f,c in faces:
        assert all(abs(x)<=2.00001 and abs(y)<=2.00001 for x,y,z in f)
        if max(z for x,y,z in f)>water+.008:
            assert min(x for x,y,z in f)>=.5 or max(x for x,y,z in f)<=-.5
print("1 m channel clear above ripple height in all six modules")
