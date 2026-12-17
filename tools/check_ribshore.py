from source.ribshore import items,keel,stocks,ribs
from source.mesh import faces
for model,paint,z in [(stocks,18,.3705),(keel,19,.7435)]:
    faces.clear()
    model()
    xs=set()
    for f,c in faces:
        if c==paint and all(abs(v[2]+items[model][3][2]-z)<1e-6 for v in f):
            xs.add(round(sum(v[0] for v in f)/len(f),4))
    assert xs=={p[0] for p in items[ribs][3]},xs
print("All seven rib stations align on one metre centres.")
