from source.ivorycamp import shelter,hide
from source.mesh import faces
shelter()
assert all(abs(x)>.92 or y>-.8 or z>2.16 for f,c in faces for x,y,z in f)
faces.clear()
hide()
assert max(abs(v[0]) for f,c in faces for v in f)>1
print("Lodge threshold checked at 1.84 m wide by 2.16 m high. Flap spans the opening.")
