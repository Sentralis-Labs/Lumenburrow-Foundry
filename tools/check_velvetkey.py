from source.velvetkey import items,bed,call,bar,proxies
from source.mesh import faces

def span(fn):
    faces.clear()
    fn()
    x0=items[fn][3][0]
    x=[x0+u for f,c in faces for u,v,z in f]
    return min(x),max(x)

left,right=span(bed)
assert left-span(call)[1]>=.8 and span(bar)[0]-right>=.8
for p in proxies["bed"]:
    assert p["size"][0]/2+.8<=min(-span(call)[1],span(bar)[0])
print("Both bedside gaps clear 800 mm")
