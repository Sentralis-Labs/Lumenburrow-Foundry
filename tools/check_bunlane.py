from source.bunlane import hollow,proxies,items
from source.mesh import faces
hollow()
def end(y):
    return sorted((round(x,5),round(z,5),c) for pts,c in faces for x,b,z in pts if abs(y-b)<1e-6)
assert end(-1.5)==end(1.5) and end(1.5)
a,b=items[hollow][-1]
assert a[1]+3==b[1]
for p in proxies["hollow"]:
    assert p["size"][2]==3
assert abs(proxies["burrow"][2]["center"][1]-.142-.519)<1e-6
print("Matched 3 m lane ends, bank proxies and 519 mm wildlife clearance.")
