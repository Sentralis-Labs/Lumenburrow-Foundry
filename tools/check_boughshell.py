from source.boughshell import items,deck,stair,gallery,pod,proxies
from source.mesh import faces
deck()
edge=max(x for pts,_ in faces for x,y,z in pts)
assert abs(edge-items[gallery][-1][0]+1.015)<1e-5
assert abs(edge+items[stair][-1][1]+1.208)<1e-5
assert abs(items[deck][-1][2]+.16-items[pod][-1][2])<1e-6
assert abs(proxies["stair"][-1]["size"][1]-1.2)<1e-6
print("Stairs and gallery align with the 1.2 m octagonal deck.")
