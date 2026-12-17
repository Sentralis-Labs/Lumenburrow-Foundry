"""Measure fragment footprints and the open shrine approach."""
from source.cragvow import portal,items
from source.mesh import faces
from math import radians,sin,cos
bounds=[]
for fn,(_,_,_,(x,y,h,yaw)) in items.items():
    faces.clear()
    fn()
    a=radians(yaw)
    points=[(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+h) for pts,_ in faces for u,v,z in pts]
    assert abs(min(z for _,_,z in points))<.001
    for pts,_ in faces:
        xs=[x+u*cos(a)-v*sin(a) for u,v,z in pts]
        assert min(xs)>1 or max(xs)<-1 or min(z+h for _,_,z in pts)>2.3,fn
    left,right,front,back=[f(p[i] for p in points) for i in (0,1) for f in (min,max)]
    for l,r,b,t in bounds:
        assert left>r or right<l or back<b or front>t,fn
    bounds.append((left,right,front,back))
print("Six grounded fragments, separate footprints, 2 m clear to 2.3 m")
