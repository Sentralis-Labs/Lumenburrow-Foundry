"""The three lobes must reach the corresponding lifting tabs in the static pose."""
from source.feltstream import beaters,shaft,items
from source.mesh import faces
def bounds(key,color):
    faces.clear()
    key()
    pos=items[key][3]
    assert pos[3]==0
    return [tuple((min(axis)+p,max(axis)+p) for axis,p in zip(zip(*pts),pos)) for pts,c in faces if c==color]
def span(parts,x):
    selected=[part for part in parts if all(x-.117<low<=high<x+.117 for low,high in part[:1])]
    assert selected
    return [(min(low for low,high in group),max(high for low,high in group)) for group in zip(*selected)]
arms=bounds(shaft,20)
tabs=[p for p in bounds(beaters,17) if p[2][0]>1.19]
for i in range(3):
    x=items[beaters][3][0]+(i-1)*.585
    arm,tab=span(arms,x),span(tabs,x)
    for (lo,hi),(a,b) in zip(arm,tab):
        assert min(hi,b)>max(lo,a)
    assert abs(sum(arm[0])-sum(tab[0]))<1e-6
print("Three cam lobe and lifting tab bounds aligned in static pose.")
