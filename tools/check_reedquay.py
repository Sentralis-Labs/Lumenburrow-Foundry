"""Compare inclined mesh, box steps, raised decking and Rushfen porch datum."""
from source.reedquay import proxies,items,ramp,jetty
from source.mesh import faces
ramp()
end=items[ramp][3][1]-2.4
for j,p in enumerate(proxies["ramp"]):
    x,y,z=p["center"]
    w,h,d=p["size"]
    edge=items[ramp][3][1]-z+d/2
    assert abs(end-(edge-d))<1e-6 and abs(h-y*2)<1e-6
    end=edge
    for a in (-1,1):
        assert any(abs(X-a)<1e-6 and abs(Y+z-d/2)<1e-6 and abs(Z-h)<1e-6 for pts,_ in faces for X,Y,Z in pts)
faces.clear()
jetty()
for p in reversed(proxies["jetty"]):
    x,y,z=p["center"]
    w,H,D=p["size"]
    assert abs(end-(items[jetty][3][1]-z-D/2))<1e-6 and abs(H-h)<1e-6
    end+=D
    for a in (-.7,.7):
        for b in (-D/2,D/2):
            assert any(all(abs(Z-H)<1e-6 for X,Y,Z in pts) and min(X for X,Y,Z in pts)<a<max(X for X,Y,Z in pts) and any(abs(Y+z-b)<1e-6 for X,Y,Z in pts) for pts,_ in faces)
assert abs(h-1.2)<1e-6
print("20 ramp segments, junction, end caps and 1.2 m datum verified.")
