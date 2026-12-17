"""Check the deck and both landings."""
from source.veinspan import items,walk,buttress,proxies
from source.mesh import faces
for fn in [walk,buttress]:
    faces.clear()
    fn()
    p=proxies[fn.__name__][0]
    assert abs(p["center"][1]+p["size"][1]/2-.3205)<1e-6
    for y in ([(j-6)*.28 for j in range(13)] if fn==walk else [0]):
        assert any(all(abs(z-.3205)<1e-6 for a,b,z in pts)
            and min(b for a,b,z in pts)<y<max(b for a,b,z in pts) for pts,_ in faces)
for _,y,_,_ in items[buttress][3]:
    assert abs(abs(y)-sum(proxies[k][0]["size"][2]/2 for k in ("walk","buttress")))<1e-6
print("13 planks meet the landing height and both joins match.")
