from source.hearthblue import oven,flue,hood,items,firebox,warmer
from source.mesh import faces
def top(model):
    faces.clear()
    model()
    return max(v[2] for f,c in faces for v in f)
assert abs(top(oven)-items[flue][3][2])<1e-6
assert items[oven][3][:1]==items[flue][3][:1]
assert abs(items[hood][3][2]-.9)<1e-6
assert items[hood][3][2]+.906-top(firebox)>.85
assert items[warmer][3][0]-.42>=.63
print("Checked oven to flue fit, hood height and warmer spacing")
