from source.jetlane import items,rails,rollers,spray,brush,blower,exitlight
from source.mesh import faces

for fn in (rails,rollers,spray,brush,blower,exitlight):
    faces.clear()
    fn()
    for x,y,z,yaw in (items[fn][3] if fn==rails else [items[fn][3]]):
        assert yaw==0
        for f,c in faces:
            xs=[p[0]+x for p in f]
            assert min(xs)>1 or max(xs)<-1 or min(p[2]+z for p in f)>1.85
    print(fn.__name__,"clear of 2.0 by 1.85 metre vehicle envelope")

faces.clear()
rails()
def cross(y):
    return sorted((x,z,c) for f,c in faces for x,v,z in f if v==y)
assert cross(-2) and cross(-2)==cross(2)
assert [p[1] for p in items[rails][3]]==[-6,-2,2,6]
print("Three matched rail joints")
