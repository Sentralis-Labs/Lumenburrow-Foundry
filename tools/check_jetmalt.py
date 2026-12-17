from source.jetmalt import bay,entry,hatch,fascia,items
from source.mesh import faces
for fn in [bay,entry,hatch,fascia]:
    faces.clear()
    fn()
    assert max(abs(x) for f,c in faces for x,y,z in f)==1.5
    assert abs(max(z for f,c in faces for x,y,z in f)-(3 if fn!=fascia else .402))<1e-6
assert [items[fn][3][0] for fn in [bay,entry,hatch]]==[-3,0,3]
print("Three metre modules and continuous fascia datum verified.")
