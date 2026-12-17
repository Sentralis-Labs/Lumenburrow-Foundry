"""Check interchangeable support sockets at each quarter turn."""
from source.petalcourt import items,post,screen,plinth,canopy
from source.mesh import faces
def dimensions(fn):
    faces.clear()
    fn()
    return [max(p[i] for pts,c in faces for p in pts) for i in range(3)]
deck=dimensions(plinth)
leg=dimensions(post)
panel=dimensions(screen)
for x,y,z,_ in items[post][3]:
    assert (y,-x,z,0) in items[post][3]
    assert abs(z-deck[2])<1e-6
    assert abs(z+leg[2]-items[canopy][3][2])<1e-6
    assert abs(x)>leg[0]+panel[0] and abs(y)>leg[1]+panel[0] and panel[2]<leg[2]
print("Four corner sockets seat against the roof and all four bays fit a screen.")
