from source.batchbay import items,hopper,conveyor,mixer,chute
from source.mesh import faces
def extents(model):
    faces.clear()
    model()
    o=items[model][3]
    return [(min(v[i] for f,c in faces for v in f)+o[i],max(v[i] for f,c in faces for v in f)+o[i]) for i in range(3)]
bin,belt,unit,ramp=map(extents,(hopper,conveyor,mixer,chute))
assert bin[0][0]<belt[0][0]<bin[0][1] and unit[0][0]<belt[0][1]<unit[0][1]
assert belt[2][1]>unit[2][1] and unit[1][0]<ramp[1][1]<unit[1][1]
print("Belt overlaps both footprints, delivers above mixer and chute starts beneath unit.")