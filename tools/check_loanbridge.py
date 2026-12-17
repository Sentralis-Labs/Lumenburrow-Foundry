"""Compare panel opening with static boxes."""
from source.loanbridge import gate,proxies
from source.mesh import faces
gate()
for pts,_ in faces:
    assert min(x for x,y,z in pts)>=.599 or max(x for x,y,z in pts)<=-.599
for p in proxies["gate"]:
    assert abs(p["center"][0])-p["size"][0]/2>=.599
print("Gate clearance 1.20 m")
