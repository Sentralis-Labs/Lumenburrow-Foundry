from source.barterhall import items,straight,corner
from source.mesh import faces
for fn in (straight,corner):
    faces.clear()
    fn()
    for axis in (0,1):
        values=[p[axis] for pts,_ in faces for p in pts]
        assert max(values)==1.5 and min(values)==-1.5
assert items[corner][3][0]-items[straight][3][0]==3
print("Both roof footprints fit the three metre pitch")
