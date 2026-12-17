from source.ringrill import run,bend,split,ring,items
from source.mesh import faces

def water(fn,axis,sign):
    faces.clear()
    fn()
    edge=[round(p[1-axis],5) for f,c in faces if c==28 for p in f if abs(p[axis]-sign)<1e-6 and abs(p[2]-.243)<1e-6]
    if not edge:return None
    return min(edge),max(edge)

for fn,ports in [(run,'WE'),(bend,'WN'),(split,'WEN'),(ring,'S')]:
    for side,axis,sign in [('W',0,-1),('E',0,1),('N',1,1),('S',1,-1)]:
        assert water(fn,axis,sign)==((-.4,.4) if side in ports else None)
row=items[run][3]+[items[split][3],items[bend][3]]
assert all(a[0]+2==b[0] and a[1:]==b[1:] for a,b in zip(row,row[1:]))
for p,q in zip(row[-2:],items[ring][3]):
    assert p[0]==q[0] and abs(p[1]+2-q[1])<1e-6
print("Five matching channel joins, 0.8 m water width at 0.243 m")
