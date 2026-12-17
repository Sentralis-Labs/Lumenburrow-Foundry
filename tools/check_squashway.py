from source.squashway import floor,front,side,back,items
from source.mesh import faces

def pts(fn):
    faces.clear()
    fn()
    return [(round(x,5),round(y,5),round(z,5),c) for f,c in faces for x,y,z in f]

p=pts(floor)
lines=[(x,y,z) for x,y,z,c in p if c==22]
assert lines and sorted(lines)==sorted((-x,y,z) for x,y,z in lines)
assert max(z for x,y,z,c in p if c!=22)==min(z for x,y,z in lines)
assert max(abs(x) for x,y,z,c in p)==3.2
for x,y,z,a in items[side][3]:
    assert round(abs(x)-.077,5)==3.2 and y==z==a==0
for fn,s in [(front,1),(back,-1)]:
    end=pts(fn)
    y=items[fn][3][1]
    assert round(s*y-.077,5)==4.875
    heights={z for x,v,z,c in pts(side) if v*s==4.875 and c==22}
    assert heights=={z for x,v,z,c in end if c==22 and z>2}
print("Four matching out-line joins and symmetric floor markings")
