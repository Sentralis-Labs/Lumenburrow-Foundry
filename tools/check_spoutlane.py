"""Check curb sockets, walking surfaces and modular pitch."""
from source.spoutlane import run,grate,crossing,items
from source.mesh import faces
for fn in (run,grate,crossing):
    faces.clear()
    fn()
    for side in (-1,1):
        border=[(x,z) for pts,_ in faces for x,y,z in pts if abs(y-side*.898)<1e-6 and z>.239]
        assert len(border)>=4
        for x in (-.629,-.365,.365,.629):
            assert any(abs(v-x)<1e-6 and abs(t-.24)<1e-6 for v,t in border)
    assert max(abs(y) for pts,_ in faces for _,y,_ in pts)==.9
assert sorted(items[fn][3][1] for fn in (run,grate,crossing))==[-1.8,0,1.8]
print("Curb edges matched on all six module ends")
