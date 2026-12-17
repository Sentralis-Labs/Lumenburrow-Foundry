from source.hammerdeep import line,channel,items
from source.mesh import faces
for fn,height in [(line,.308),(channel,.224)]:
    faces.clear()
    fn()
    xs=[p[0] for p in items[fn][3]]
    assert all(b-a==3 for a,b in zip(xs,xs[1:]))
    def edge(x):
        return sorted((round(y,5),round(z,5),c) for f,c in faces for u,y,z in f if abs(u-x)<1e-6)
    assert edge(1.5)==edge(-1.5)
    assert any(z==height for y,z,c in edge(1.5))
    print(fn.__name__,len(xs)-1,"aligned joints at height",height)

from source.hammerdeep import support
faces.clear()
line()
decks=[v[2] for f,c in faces for v in f if abs(v[1])>1.2]
faces.clear()
support()
bottom=min(v[2] for f,c in faces for v in f)
for x,y,z,rotation in items[support][3]:
    assert abs(z+bottom-max(decks))<1e-6 and rotation==90
print("Gallery support feet meet the side decks")
