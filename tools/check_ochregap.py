from source.ochregap import span,proxies
from source.mesh import faces
span()
for pts,_ in faces:
    if min(h for x,y,h in pts)<2.12:
        assert min(y for x,y,h in pts)>.69 or max(y for x,y,h in pts)<-.69
steps=proxies["stair"]
for j in range(6):
    assert abs(steps[2*j]["size"][1]-.156*(1+j))<1e-6
    assert abs(steps[2*j+1]["size"][1]-.156*(12-j))<1e-6
print("Confirmed unobstructed 1.38 m by 2.12 m underpass and 12 switchback rises.")
