from source.mossheel import wicket,wattle,window,thatch,foundation,items
from source.mesh import faces
for m in [wicket,wattle,window,thatch,foundation]:
    faces.clear()
    m()
    points=[v for f,c in faces for v in f]
    xs,ys,zs=zip(*points)
    if m==foundation:
        assert abs(max(zs)-1.426)<1e-6
    else:
        assert abs(max(xs)-min(xs)-4)<1e-6,m
        if m!=thatch:
            assert abs(max(zs)+1.426-items[thatch][3][0][2])<1e-6
print("4 m cottage grid, 1.426 m foundation and 6.626 m roof seat verified")
