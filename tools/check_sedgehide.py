from source.sedgehide import platform,corner,shelter,items,proxies
from source.mesh import faces
for fn in (platform,corner,shelter):
    faces.clear()
    fn()
    assert sum(abs(z-.6)<1e-6 for pts,_ in faces for x,y,z in pts)>=48
for name in ("platform","corner"):
    assert items[globals()[name]][2][1]==.6
assert items[corner][3][1]-items[platform][3][1]==2.4
assert items[shelter][3][0]-items[corner][3][0]==2.4
assert list(proxies["shelter"][-2]["size"])==[2.4,.6,2.4]
print("Deck and hide surfaces agree at 60 cm elevation")
