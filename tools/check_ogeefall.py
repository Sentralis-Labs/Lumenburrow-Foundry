from source.ogeefall import rose,lancet,portal
from source.mesh import faces
for bay in (rose,lancet,portal):
    faces.clear()
    bay()
    x,y,z=zip(*(p for pts,c in faces for p in pts))
    assert (min(x),max(x),min(z),max(z))==(-2,2,0,5)
print("Checked three 4 m by 5 m bays.")
