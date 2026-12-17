from source.loopliner import items,cab,carriage,joint,motor,pod,rescue
from source.mesh import faces

def pts(fn):
    faces.clear()
    fn()
    return [(u+items[fn][3][0],v,w) for f,c in faces for u,v,w in f]
for fn in (cab,carriage,motor,pod,rescue):
    pts(fn)
    for f,c in faces:
        if min(w for u,v,w in f)<.83999:
            assert min(v for u,v,w in f)>.434 or max(v for u,v,w in f)<-.434
    assert any(abs(z-.84)<.00001 and abs(y)>1.2 for x,y,z in pts(fn))
assert abs(min(x for x,y,z in pts(cab))-max(x for x,y,z in pts(joint)))<.00001
assert abs(max(x for x,y,z in pts(carriage))-min(x for x,y,z in pts(joint)))<.00001
print("Five clear 868 mm beam slots at an 840 mm seating depth and flush gangway ends")
