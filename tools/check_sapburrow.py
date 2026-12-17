from source.sapburrow import arch,mouth,proxies
from source.mesh import faces

for fn in (arch,mouth):
    faces.clear()
    fn()
    for f,c in faces:
        if min(z for x,y,z in f)<2:
            assert min(x for x,y,z in f)>=.9 or max(x for x,y,z in f)<=-.9
    for p in proxies[fn.__name__]:
        x,y,z=p["center"]
        w,h,d=p["size"]
        assert y-h/2>=2 or abs(x)-w/2>=.9
print("Both passages clear a 1.8 by 2 m envelope")
