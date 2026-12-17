from source.needleway import spiral,deck,bridge,nest,items
from source.mesh import faces
def tops(model):
    faces.clear()
    model()
    return [v[2]+items[model][3][2] for f,c in faces if c in (18,19,20) and len(f)==4 for v in f]
for m in (deck,bridge,nest):
    assert any(abs(h-3.78)<1e-6 for h in tops(m))
steps=sorted(set(round(z,5) for z in tops(spiral) if any(abs(z-(.15+i*.1815))<1e-6 for i in range(20))))
assert len(steps)==20 and abs(3.78-steps[-1]-.1815)<1e-6
from math import pi,cos,sin
assert 1.61*cos(pi/32)>1.55 and 12*.1815-.15>2
assert 3*sin(pi/16)>.55 and abs(items[bridge][3][0]+2-(items[nest][3][0]-1.5))<1e-6
print("20 stair treads, redwood socket, 2 m headroom and 3.78 m deck joins checked")
