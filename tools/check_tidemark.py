from source.tidemark import items,fan,landing,arch,proxies
a,b=items[landing][-1]
assert b[1]-a[1]==2.4 and items[fan][-1][1]==a[1]-1.2
assert items[arch][-1][2]==items[landing][2][1]==.62
for i,p in enumerate(proxies["fan"][1:]):
    assert abs(p["size"][1]-.155*(4-i))<1e-6
print("Verified 2.4 m landings, flood arch and four 155 mm rises.")
from source.mesh import faces
fan()
for i in range(4):
    tops=[pts for pts,_ in faces if all(abs(z-.155*(4-i))<1e-6 for x,y,z in pts) and min(y for x,y,z in pts)<-.81]
    assert len(tops)==7
    for a,b in zip(tops,tops[1:]):
        assert len(set(a)&set(b))==2
print("All 24 internal radial joins share both endpoints.")
