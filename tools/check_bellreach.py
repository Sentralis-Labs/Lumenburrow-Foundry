"""Verify ramp collision steps and mesh alignment at the pier."""
from source.bellreach import pier,ramp,items,proxies,route_height
from source.mesh import faces

cursor=4.5
for j,p in enumerate(proxies["ramp"]):
    y=p["center"][2]-items[ramp][3][1]
    w,h,d=p["size"]
    assert abs(y+d/2-cursor)<1e-6 and w==2
    assert abs(h-.145-.05*j)<1e-6
    cursor=y-d/2
assert abs(cursor-2.5)<1e-6
assert abs(h-items[pier][2][1])<.026
ramp()
assert max(pt[1] for pts,c in faces for pt in pts)==1
assert abs(max(pt[2] for pts,c in faces for pt in pts if abs(pt[0])==1)-.62)<.001
faces.clear()
pier()
assert max(pt[2] for pts,c in faces for pt in pts if abs(pt[0])==2)==.62
assert .01<route_height-.9-.62<.03
print("Ramp meets deck with 25 mm final proxy rise")
