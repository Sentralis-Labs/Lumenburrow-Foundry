from source.propbank import pontoon,items
from source.mesh import faces
pontoon()
pts=[p for ps,c in faces for p in ps if abs(p[0])<1.201]
assert min(p[1] for p in pts)==-1.2 and max(p[1] for p in pts)==1.2
tops=[ps for ps,c in faces if all(abs(z-.59)<1e-5 for x,y,z in ps)]
assert len(tops)==10
edges=[y for ps in tops for x,y,z in ps]
assert abs(min(edges)+2.4-max(edges)-.007)<.00001
assert items[pontoon][-1][1][1]-items[pontoon][-1][0][1]==2.4
print("Matched 2.4 m pontoons with 7 mm board gaps and level deck.")
