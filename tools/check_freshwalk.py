from source.freshwalk import bay,curb
from source.mesh import faces
for model in [bay,curb]:
    faces.clear()
    model()
    pts=[p for f,c in faces for p in f]
    for sign in [-1,1]:
        assert max(x*sign for x,y,z in pts)==1.5
        assert all(any(abs(x-sign*1.5)<1e-6 and y==k and abs(z-.24)<1e-6 for x,y,z in pts) for k in [-1,1])
    if model==curb:
        assert min(abs(x) for f,c in faces if c==20 for x,y,z in f if z==.021)>=.736
print("Matched 3 m bay edges at 24 cm and checked a 1.472 m dropped center")