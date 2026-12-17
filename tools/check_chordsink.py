from source.chordsink import gate,bridge
from source.mesh import faces
gate()
assert min(z for f,c in faces for x,y,z in f if abs(x)<1)>2.63
faces.clear()
bridge()
assert abs(max(z for f,c in faces for x,y,z in f)-.327)<1e-6
print("Portal and bridge headroom passed")
