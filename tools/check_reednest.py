from source.reednest import pond,hut,raft,brood,items
from source.mesh import faces
pond()
surface=max(z for f,c in faces if c==26 for x,y,z in f)
for part in [hut,raft,brood]:
    faces.clear()
    part()
    low=min(z for f,c in faces for x,y,z in f)
    assert abs(low+items[part][3][2]-surface)<1e-5
print("Three floating groups meet the pond surface at",surface)