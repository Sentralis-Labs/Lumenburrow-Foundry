from source.coalcoil import items,desk,roller,mold,form
from source.mesh import faces

def bounds(fn):
    faces.clear()
    fn()
    return [(min(t),max(t)) for t in zip(*(v for f,c in faces for v in f))]

bounds(desk)
top=max((v[2] for f,c in faces for v in f if c==19))
assert abs(top-.918)<1e-6
for fn in (roller,mold,form):
    (xl,xr),(yf,yb),(lo,hi)=bounds(fn)
    x,y,z,_=items[fn][3]
    if fn==form:x,y,z=0,1.153,top
    assert abs(z+lo-top)<1e-6
    assert x+xl>-1.188 and x+xr<1.188
    assert y+yf>1.263-.5565 and y+yb<1.263+.453-.132
    if fn==roller:end=x+xr
    if fn==mold:assert x+xl>end
print("Paste mill and mold fit together. Plate fits as an alternate.")
