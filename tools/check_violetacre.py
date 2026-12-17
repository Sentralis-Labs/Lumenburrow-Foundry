from source.violetacre import bed,bush,items
from source.mesh import faces
bed()
assert max(z for pts,c in faces for x,y,z in pts)==.388
assert all(p[2]==.388 for p in items[bush][-1])
assert items[bed][-1][1][1]-items[bed][-1][0][1]==3
print("Lavender plants seated on 388 mm ridges at a continuous 3 m join.")
