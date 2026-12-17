"""Check the parked slider and gateway below its overhead track."""
from source.pinehalter import stall,proxies
from source.mesh import faces
stall()
xs=[x for pts,c in faces for x,y,z in pts if z<2.2]
assert min(abs(x) for x in xs)>.7
l,r,t=proxies["stall"]
gap=r["center"][0]-l["center"][0]-(l["size"][0]+r["size"][0])/2
assert gap>1.4 and t["center"][1]-t["size"][1]/2>2.3
print("Over 1.4 m wide by 2.3 m high available at stall door")
