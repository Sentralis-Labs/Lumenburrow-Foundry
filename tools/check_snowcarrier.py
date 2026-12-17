from source.snowcarrier import items,cabin,hanger,line,tower
from source.mesh import faces
def bounds(f):
    faces.clear()
    f()
    return list(zip(*(p for pts,c in faces for p in pts)))
assert abs(max(bounds(cabin)[2])+items[cabin][-1][2]-items[hanger][-1][2])<1e-5
assert abs(max(bounds(tower)[2])-6.938)<.001
x,y,z=bounds(line)
assert max(x)-min(x)==6 and abs(max(z)-.09)<.0001
assert abs(items[hanger][-1][2]+1.651-6.983)<1e-6
assert items[line][-1][0][1]==items[cabin][-1][1]
print("Gondola, hanger and sheaves aligned with 6 m cables at 6.983 m.")
