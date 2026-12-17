"""Measure step runs and landings before Godot sweeps the upper court."""
from source.hillfold import items, steps, ramp, wall, proxies
from source.mesh import faces

for fn, rise in ((steps,.16),(ramp,.05)):
    faces.clear()
    fn()
    assert abs(max(v[2] for poly,c in faces for v in poly)-.8)<.00001
    x,y,z,yaw=items[fn][3]
    assert (x,1,0,0) in items[wall][3] and yaw==0 and z==0
    end,top=-2,0
    for part in proxies[fn.__name__]:
        a,b,c=part["center"]
        width,height,depth=part["size"]
        assert width==2 and a==0 and abs(y-c-depth/2-end)<.00001
        end=y-c+depth/2
        assert abs(b+height/2-top-rise)<.00001
        top=b+height/2
    assert abs(end)<.00001 and abs(top-items[wall][2][1])<.00001
print("Continuous 2 m runs verified to 0.80 m landing")
