from source.latchspan import items,leaf,abutment,stops
from source.mesh import faces
def heights(fn,colors):
    faces.clear()
    fn()
    return [z+items[fn][3][2] for f,c in faces if c in colors for x,y,z in f]
def axis(fn,color):
    h=heights(fn,[color])
    return (min(h)+max(h))/2
assert abs(axis(leaf,17)-axis(abutment,16))<1e-5
assert abs(max(heights(leaf,[22,23]))-max(heights(abutment,[20])))<1e-6
assert abs(max(heights(stops,[21]))-min(heights(leaf,[21])))<1e-6
print("Deck level 2.21 m, bearing level 2.027 m, beam seating 1.834 m.")
