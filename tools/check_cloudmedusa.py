from source.cloudmedusa import skids,basket,tendrils,envelope,items
from source.mesh import faces
def interval(model):
    faces.clear()
    model()
    h=items[model][3][2]
    vals=[z+h for f,c in faces for x,y,z in f]
    return min(vals),max(vals)
base,deck,rope,bell=map(interval,(skids,basket,tendrils,envelope))
assert abs(base[1]-deck[0])<.001
assert deck[0]<rope[0]<deck[1] and bell[0]+.286<rope[1]<bell[1]
print("Mounting elevations",base,deck,rope,bell)