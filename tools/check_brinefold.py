from source.brinefold import pond,items,sluice
from source.mesh import faces
pond()
a,b=items[pond][-1]
assert a[0]==b[0]==items[sluice][-1][0] and b[1]-a[1]==2
def seam(y):
    return {(round(x,5),round(z,5)) for pts,_ in faces for x,v,z in pts if abs(v-y)<1e-7}
assert seam(1)==seam(-1)
assert {(-.152,.1805),(.152,.1805)}<=seam(1)
print("Both 2 m pond rims match across a 304 mm brine channel.")
