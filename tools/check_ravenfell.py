"""Check the raised and closed gate and the travel channel."""
from source.ravenfell import items, portcullis, proxies
x,y,z,yaw = items[portcullis][3]
w,h,d = items[portcullis][2]
assert x==yaw==0 and z>=2.3 and h>2
for part in proxies["gatehouse"]:
    a,b,c = part["center"]
    width,height,depth = part["size"]
    assert abs(a)>(width+w)/2 or abs(c+y)>(depth+d)/2
print("Gate slot clear along full travel, open height",z)
