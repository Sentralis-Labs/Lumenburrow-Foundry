from source.cutgalley import items
from source.mesh import faces
for model,(_,_,_,(x,y,z,yaw)) in items.items():
    faces.clear()
    model()
    for f,c in faces:
        for a,b,h in f:
            assert abs(a+x)<3.84 and b+y<.85 and h+z<2.13,model.__name__
            assert b+y>-.112,model.__name__
print("All furniture fits 7.68 x 1.70 x 2.13 m interior with a straight clear aisle.")