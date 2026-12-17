"""Match collision edges and sample walking surfaces across the joint."""
from source.lockbend import bay,turn,items
from source.mesh import faces
for fn,direction in ((bay,1),(turn,-1)):
    faces.clear()
    fn()
    w,h,d=items[fn][2]
    x,y,z,_=items[fn][3]
    assert abs(y+direction*d/2+1.2)<1e-6 and h==.36
    for lane in (-.65,.11,.67):
        assert any(all(abs(c-h)<1e-6 for a,b,c in pts)
            and min(a+x for a,b,c in pts)<lane<max(a+x for a,b,c in pts)
            and min(abs(b+y+1.2) for a,b,c in pts)<.004 for pts,_ in faces)
print("Walking surfaces meet within 4 mm on each side of the joint.")
