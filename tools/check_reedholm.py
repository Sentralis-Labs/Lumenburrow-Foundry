from source.reedholm import items,flight,granary
from source.mesh import faces
flight()
step=max(y for f,c in faces for x,y,z in f if abs(z-1.8)<1e-6)
faces.clear()
granary()
porch=min(y for f,c in faces for x,y,z in f if abs(z-1.8)<1e-6)
assert abs(items[flight][3][1]+step-items[granary][3][1]-porch)<.001
print("Landing seats within one millimetre on the 1.80 m platform.")
