from source.chainford import items,ferry,proxies
from source.mesh import faces
ferry()
assert proxies["ferry"][0]["size"][1]==.62
for fn,(_,_,_,pos) in items.items():
    if fn!=ferry:
        assert pos[2]==.62
        assert any(min(x for x,y,z in pts)<=pos[0]<=max(x for x,y,z in pts) and min(y for x,y,z in pts)<=pos[1]<=max(y for x,y,z in pts) and all(abs(z-.62)<1e-6 for x,y,z in pts) for pts,_ in faces)
print("All five fixture origins lie on deck planks at the Bellreach 620 mm datum.")
