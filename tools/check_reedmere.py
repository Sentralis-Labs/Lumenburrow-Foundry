"""Check both feet and scale in metres."""
from source import reedmere as recipe, mesh
for fn in recipe.items:
    mesh.faces.clear()
    fn()
    vertices=[v for face,_ in mesh.faces for v in face]
    assert min(z for x,y,z in vertices)==0
    for sign in (-1,1):
        ground={(x,y) for x,y,z in vertices if x*sign>0 and z==0}
        assert len(ground)==4
    print(fn.__name__,max(z for x,y,z in vertices),"m high, both feet grounded")
