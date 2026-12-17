from source.vaultstep import bars,items,route,proxies
from source.mesh import faces
bars()
assert min(abs(x) for pts,_ in faces for x,y,h in pts if h<2.10)>.49
assert route[0][1] > 2.1-items[bars][-1][1]
assert -route[1][1]-items[bars][-1][1]-1.5>.6
assert all(abs(p["center"][0])>p["size"][0]/2+.51 for p in proxies["bars"][:4])
print("Approach, landing extension and overhead traverse clearance checked.")
