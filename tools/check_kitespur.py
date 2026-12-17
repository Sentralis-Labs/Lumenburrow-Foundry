"""Validate crank axis and blade sweep in assembled coordinates."""
from source.kitespur import vane,pump,base,items
from source.mesh import faces
from math import hypot
base()
assert abs(max(z for points,_ in faces for _,_,z in points)-items[pump][3][2])<.0001
x,y,z,_=items[vane][3]
u,v,w,_=items[pump][3]
assert x==u and abs(z+1.66-w-4.493)<.0001
faces.clear()
vane()
radius=max(hypot(a,c-1.66) for points,_ in faces for a,b,c in points)
assert z+1.66-radius>3.2
assert v-y>.95+.252
print("Aligned hub, clear 360 degree blade sweep",radius)
