from source.brickmarch import flat,stoop,wrap,oriel,landing
from source.mesh import faces
for f in (flat,stoop,wrap,oriel,landing):
    faces.clear()
    f()
    x,y,z=zip(*(p for pts,c in faces for p in pts))
    assert min(z)==0 and max(z)==3 and max(x)-min(x)<=4.05
print("All five modules stack on three meter storeys.")
