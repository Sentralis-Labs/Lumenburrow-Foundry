from source.pawstation import cargo,passenger,items
from source.mesh import faces

for fn,w,l in [(cargo,.424,1.286),(passenger,.493,1.069)]:
    faces.clear()
    fn()
    v=[(round(x,5),round(y,5),round(z,5)) for f,c in faces for x,y,z in f]
    assert min(z for x,y,z in v)==0
    assert {(x,y) for x,y,z in v if z==0}=={(round(s*w+t*.0505,5),a*l) for s in [-1,1] for t in [-1,1] for a in [-1,1]}
    assert min(y for x,y,z in v)+items[fn][3][1]>.3
    assert max(abs(x) for x,y,z in v)<.6
print("Two sleds, four grounded runners, clear approach and 1.2 m transport width")
