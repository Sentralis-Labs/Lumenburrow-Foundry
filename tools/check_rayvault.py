from source.rayvault import prism,shutter,splitter,sun,focus,axis
from source.mesh import faces
for fn,n in [(prism,1),(shutter,1),(splitter,3),(sun,1),(focus,1)]:
    faces.clear()
    fn()
    ports=[pts for pts,c in faces if len(pts)==8+(4 if fn==sun else 0) and c==(24 if fn in (sun,focus) else 27) and abs(sum(z for x,y,z in pts)/len(pts)-axis)<1e-6]
    assert len(ports)>=2*n,fn
print("Five optical modules at the 1.248 m reference plane.")
