from source.stepwater import bank,shoulder,ascent,cascade,items
from source.mesh import faces
for m in [bank,shoulder,ascent]:
    faces.clear()
    m()
    xs,ys,zs=zip(*(v for f,c in faces for v in f))
    assert abs(max(zs)-.9)<1e-6 if m!=ascent else any(abs(z-.9)<1e-6 for z in zs)
    if m!=ascent:
        assert min(xs)==-1.5 and max(xs)==1.5
        assert abs(max(ys)-min(ys)-2)<1e-6
    else:
        for i in range(5):
            assert any(abs(z-(i+1)*.18)<1e-6 for z in zs)
faces.clear()
cascade()
assert abs(max(v[1] for f,c in faces if c==26 for v in f)+items[cascade][3][1]-1)<.05
print("3 by 2 m base, 900 mm lift, five steps and spill lip overlap checked.")
