from source.rushcabin import hull,gangway,cabin,hatch,items
from source.mesh import faces
def top(model,paint=None):
    faces.clear()
    model()
    return items[model][3][2]+max(z for f,c in faces if paint is None or paint==c for x,y,z in f)
assert abs(top(hull,25)-1.3)<1e-6
assert abs(top(gangway,26)-top(hull,25))<1e-6
assert abs(top(hull,25)-items[cabin][3][2])<1e-6
assert abs(top(cabin)-items[hatch][3][2])<1e-6
print("Deck, gangway and cabin meet at 1.3 m and skylight at 3.6015 m.")