from source.deepbore import arch,signal,walk,items
from source.mesh import faces
from math import cos,pi,hypot
def points(m):
    faces.clear()
    m()
    return [v for f,c in faces for v in f]
# Looprail bounding envelope, including the roof vents and side stripes.
radius=3.28*cos(pi/32)
w,h=1.47,3.87
assert hypot(w,h-1.8)<radius
assert all(abs(y)>w+.1 or z>h+.2 for x,y,z in points(arch))
assert all(abs(y)>w+.1 or z>h+.2 for x,y,z in points(signal))
assert min(y for x,y,z in points(walk))+items[walk][3][0][1]>w+.3
assert max(x for x,y,z in points(arch))-min(x for x,y,z in points(arch))==3
print("3 m tunnel pitch, 2.94 m wide by 3.87 m high rolling stock envelope verified")
