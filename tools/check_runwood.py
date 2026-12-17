"""Check continuous support down the center of the crossing."""
from source.runwood import items, path, stones, stumps, proxies
from source.collision import box

spans = []
for tile in (path,stones,stumps):
    _,_,size,(x,y,z,yaw) = items[tile]
    assert yaw == 0
    parts = [box(0,size[1]/2,0,*size)] if size else proxies[tile.__name__]
    for part in parts:
        a,b,c = part["center"]
        w,h,d = part["size"]
        assert abs(x+a)+.12 <= w/2 and abs(z+b+h/2-.42)<1e-6
        spans.append((y-c-d/2,y-c+d/2))
spans.sort()
for left,right in zip(spans,spans[1:]):
    assert abs(left[1]-right[0]) < .00001
assert spans[0][0] < -3 and spans[-1][1] > 3
print("Continuous support for six meters at 0.42 m verified")
