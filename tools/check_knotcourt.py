from source.knotcourt import turn,border,items
from source.mesh import faces
from math import sin,cos,radians

tiles={}
for fn in [turn,border]:
    faces.clear()
    fn()
    for x,y,z,angle in items[fn][3]:
        a=radians(angle)
        tiles[x,y]=[(round(u*cos(a)-v*sin(a),5),round(u*sin(a)+v*cos(a),5),c) for f,c in faces for u,v,h in f if h>.2]
count=0
for (x,y),pts in tiles.items():
    for dx,dy in [(1,0),(0,1)]:
        other=tiles.get((x+dx*2,y+dy*2))
        if other is None:continue
        def edge(p,s):
            return sorted((u*dy+v*dx,c) for u,v,c in p if (u*dx+v*dy)*s>.99)
        assert edge(pts,1) and edge(pts,1)==edge(other,-1)
        count+=1
assert count==16
print("Matched all sixteen inlay seams including rotated corner bands")
