"""Check all root strands over the central lane."""
from source.hartmere import bower
from source.mesh import faces
bower()
h=min(z for pts,c in faces if min(a for a,b,z in pts)<.437 and max(a for a,b,z in pts)>-.437 for a,b,z in pts)
print("Centre lane minimum overhead",h)
assert h>2.15
