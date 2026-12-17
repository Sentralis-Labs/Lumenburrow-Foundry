from source.prismhush import shelf,items
from source.mesh import faces
shelf()
a,b=items[shelf][-1]
for i in range(6):
    pts=[x for ps,_ in faces for x,y,z in ps if abs(y+1.2275-i*.491)<1e-6 and abs(z-.282)<1e-6]
    assert min(pts)<-.71 and max(pts)>.71
assert abs(b[1]-a[1]-2.455)<1e-6
print("Checked uninterrupted 1.42 m central shelf and adjacent modules.")
