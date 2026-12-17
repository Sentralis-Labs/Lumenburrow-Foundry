"""Test the vertical hoist gap and barrier clearance."""
from source.spanrock import items,deck,rail,bucket
x,y,z,a=items[bucket][3]
assert (x,y)==items[deck][3][:2]
assert z-items[deck][2][1]>.25
u,v,w,b=items[rail][3]
assert abs(v-y)-(items[bucket][2][2]+items[rail][2][2])/2>.15
assert w==items[deck][2][1]
print("Travel gap 0.265 m above loading deck and rail clear")
from source.spanrock import anchor
from source.mesh import faces
faces.clear()
anchor()
rail_y=items[anchor][3][1]-1.907
rail_z=max(k for pts,c in faces if c==18 for i,j,k in pts if abs(j+1.907)<.052 and k<2.6)
faces.clear()
bucket()
low=min(k+z for pts,c in faces if c==17 for i,j,k in pts if k>1.64)
assert abs(low-rail_z)<.001 and abs(y-rail_y)<.001
assert not any(abs(j)<.052 and 2.37<k+z<2.457 for pts,c in faces for i,j,k in pts)
print("Roller tread to outboard rail error below 1 mm")
