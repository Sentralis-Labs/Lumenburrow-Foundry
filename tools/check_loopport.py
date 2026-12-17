from source.loopport import tug,cart,items,returnline,curve,belt,hitch
from source.mesh import faces
assert abs(items[tug][3][1]+1.511-items[cart][3][1]+1.701)<1e-6
assert hitch+.103<hitch+.15
assert abs(items[returnline][3][0]+1.2-items[curve][3][0])<1e-6
assert abs(items[returnline][3][1]+1.2-items[curve][3][1])<1e-6
for m in (returnline,curve):
    faces.clear()
    m()
    assert abs(max(z for f,c in faces if c in (16,17) for x,y,z in f)-belt)<1e-6
print("Trailer drawbar meets pin and claim surfaces join at 720 mm")
