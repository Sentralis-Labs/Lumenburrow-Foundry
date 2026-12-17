"""Match the deck to the ladder landing and rear rope rail segments."""
from source.branchwake import items,rail,ladder,platform,proxies
from source.mesh import faces
platform()
deck=proxies["platform"][0]
w,h,d=deck["size"]
level=deck["center"][1]+h/2
assert abs(max(z for pts,c in faces for x,y,z in pts)-level)<.006
for x,y,z,a in items[rail][3]:
    assert abs(z-level)<1e-6
    b,t,r=items[rail][2]
    assert abs(x)+b/2<=w/2 and 0<=d/2-y-r/2<.03
assert abs(items[ladder][3][1]+d/2+items[ladder][2][2]/2)<.03
print("Both rails meet rear deck and front ladder aligns")
