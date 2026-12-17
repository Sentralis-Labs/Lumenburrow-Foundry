from source.barkmill import grinder,hammer,items
from source.mesh import faces

faces.clear()
grinder()
surface=[(x,y,z) for f,c in faces if c==18 for x,y,z in f]
top=max(z for x,y,z in surface)
assert abs(top-.978)<.00001
ax,ay,az,_=items[grinder][3]
bx,by,bz,_=items[hammer][3]
faces.clear()
hammer()
feet=[(x+bx-ax,y+by-ay) for f,c in faces for x,y,z in f if abs(z)<.00001]
assert feet and abs((az+top)-bz)<.00001
assert all(min(x for x,y,z in surface)<=u<=max(x for x,y,z in surface) and abs(v)<=.305 for u,v in feet)
print("Hammer head rests on the tool pad at 978 mm")

from source.barkmill import block
faces.clear()
block()
assert abs(max(z for f,c in faces if c==18 for x,y,z in f)-min(z for f,c in faces if c==30 for x,y,z in f))<.00001
print("Knife meets the bark")
