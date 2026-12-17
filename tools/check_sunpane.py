from source.sunpane import window,roof,entry,ridge,items
from source.mesh import faces
for m in [window,roof,ridge,entry]:
    faces.clear()
    m()
    p=[v for f,c in faces for v in f]
    if m==entry:
        assert all(abs(y)>.93 for x,y,z in p if z<2.35)
    else:
        assert abs(max(v[0] for v in p)-min(v[0] for v in p)-3)<1e-6
        if m==window:
            assert max(v[2] for v in p)==items[roof][3][0][2]
print("3 m glazed repeats, 4 m eaves, 1.86 m opening")
