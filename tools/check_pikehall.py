"""Check shared piers, floors and eaves on the three metre grid."""
from source.pikehall import entry,shutters,gable,roof,items
from source.mesh import faces
for key in (entry,shutters,roof,gable):
    faces.clear()
    key()
    verts=[v for pts,_ in faces for v in pts]
    assert abs(min(x for x,y,z in verts)+1.5)<1e-5 and abs(max(x for x,y,z in verts)-1.5)<1e-5
    if key in (entry,shutters):
        assert abs(max(z for x,y,z in verts)-5.3)<1e-5
        for s in (-1,1):
            for h in (2.6,2.826,5.3):
                assert any(abs(x-s*1.5)<1e-6 and abs(z-h)<1e-6 for x,y,z in verts)
assert [x for x,y,z,r in items[roof][-1]]==[-3,0,3]
assert all(z==5.3 for x,y,z,r in items[roof][-1])
assert items[gable][-1][2]==5.3
assert [x for x,y,z,r in items[shutters][-1]]==[-3,3]
print("Ground and projecting floors, 3 m bay spans and roof seats checked.")
