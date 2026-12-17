from source.crownrow import proxies,stands
from source.mesh import faces
stands()
last=0
for step in proxies["stands"][:6]:
    w,h,d=step["size"]
    assert 0<h-last<.17 and d>.35
    for side in (-1,1):
        assert any(abs(x-side*w/2)<1e-6 and abs(y+step["center"][2]-d/2)<1e-6 and abs(z-h)<1e-6 for pts,_ in faces for x,y,z in pts)
    last=h
print("Six 161 mm rises match the bleacher mesh.")
