from source.hazelbend import hurdle,unfinished,shutter,items
from source.mesh import faces

for fn in [hurdle,unfinished,shutter]:
    faces.clear()
    fn()
    x=[u for f,c in faces for u,v,w in f]
    assert abs(min(x)+1)<1e-6 and abs(max(x)-1)<1e-6
    if fn!=hurdle:
        assert abs(max(z for f,c in faces for u,v,z in f)-2.348)<1e-6
    assert items[fn][2][0]==2
assert [items[f][3][0] for f in [hurdle,unfinished,shutter]]==[-2,0,2]
print("All three measured panels share the 2 m bay")
