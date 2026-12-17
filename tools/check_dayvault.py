from source.dayvault import pylon,seal,items,lintel
from source.mesh import faces
pylon()
space=min(abs(x) for f,c in faces for x,y,z in f)
faces.clear()
seal()
assert space>.9 and max(abs(x) for f,c in faces for x,y,z in f)<space
assert max(z for f,c in faces for x,y,z in f)<items[lintel][3][2]
print("Door fits between gate piers and below lintel. Minimum opening:",space*2)
