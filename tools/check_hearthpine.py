from source.hearthpine import gable,wall,roof,dais,hearth,items
from source.mesh import faces
def bounds(m):
    faces.clear()
    m()
    return [p for f,c in faces for p in f]
door=bounds(gable)
assert min(abs(y) for x,y,z in door if z<2.2)>.75
assert min(z for x,y,z in door if abs(y)<.75)>2.2
space=items[dais][3][1][1]-max(abs(y) for x,y,z in bounds(dais))-max(abs(y) for x,y,z in bounds(hearth))
assert space>.8,space
for m in [roof,wall]:
    vs=bounds(m)
    assert abs(max(x for x,y,z in vs)-min(x for x,y,z in vs)-3)<1e-6
print("Three metre repeat, 1.5 m clear doorway and hearth aisle",space)
