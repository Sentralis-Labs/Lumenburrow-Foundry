from source.bowhall import frame,ridge,roof,vent,gable,entrance,items
from source.mesh import faces

def vertices(fn):
    faces.clear()
    fn()
    return [(x,y,z) for f,c in faces for x,y,z in f]

def top(fn):
    return max(p[2] for p in vertices(fn))

assert abs(top(frame)-items[ridge][3][0][2])<.00001
for fn in [roof,vent]:
    v=vertices(fn)
    assert min(y for x,y,z in v)==-1 and max(y for x,y,z in v)==1
    seat=min(z for x,y,z in v if abs(x)<.0001)
    assert abs(seat+items[fn][3][2]-top(frame)-top(ridge))<.001
vertices(gable)
seat=min(z for f,c in faces if c==20 for x,y,z in f)
for x,y,z,a in items[gable][3]:
    assert abs(top(entrance)-z-seat)<.00001
assert items[roof][3][1]+1==items[vent][3][1]-1
assert [y for x,y,z,a in items[frame][3]]==[-2,0,2]
print("Cruck bearings, gable seat and two continuous 2 m bays")

for end in [-1,1]:
    overlap=max(y for x,y,z in vertices(gable))
    assert abs(items[gable][3][int(end>0)][1])-overlap<=2
print("Both gable caps reach the outer roof bays")
