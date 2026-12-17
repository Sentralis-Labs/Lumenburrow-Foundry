from source.skygirder import straight,curve,pier,offset,stop,items
from source.mesh import faces

def points(fn):
    faces.clear()
    fn()
    return [(round(x,6),round(y,6),round(z,6)) for f,c in faces for x,y,z in f]
for fn in [pier,offset]:
    assert max(z for x,y,z in points(fn))==5
v=points(straight)
assert {x for x,y,z in v if z==1.2}=={-3,3}
w=points(curve)
assert {y for x,y,z in v if x==3 and z==1.2}=={y for x,y,z in w if x==0 and z==1.2}=={-.434,.434}
assert items[straight][3][0][0]+3==items[straight][3][1][0]-3
assert items[straight][3][1][0]+3==items[curve][3][0]
assert items[stop][3][2]==6.2
print("6 m spans meet the 18 m radius at the same 868 mm running face")
x,y,z,a=items[pier][3][-1]
assert abs((x-6)**2+(y-18)**2-18**2)<1e-6
assert a==12 and z==0
print("Curve pier is centered on the 12 degree bearing")
