from source.skatebolt import quarter,kicker,funbox,curve,ramp,boxline,proxies,pyramid,rail,pad
from source.mesh import faces
for fn,path in [(quarter,curve),(kicker,ramp),(funbox,boxline)]:
    faces.clear()
    fn()
    for x,z in path:
        assert any(abs(px-x)<1e-6 and abs(h-z)<1e-6 for f,c in faces for px,y,h in f)
    for b in proxies[fn.__name__]:
        x,y,d=b["center"]
        if abs(y-b["size"][1]/2)>1e-6:continue
        height=next(h+(v-h)*(x-a)/(u-a) for (a,h),(u,v) in zip(path,path[1:]) if a<=x<=u)
        assert abs(y*2-height)<1e-5
for fn,h in [(pyramid,.96),(rail,.629),(pad,.286)]:
    faces.clear()
    fn()
    assert any(abs(sum(v[2] for v in f)/len(f)-h)<1e-6 for f,c in faces)
print("Verified ramp profile contacts, proxy midpoints, bank, rail and pad datum")
