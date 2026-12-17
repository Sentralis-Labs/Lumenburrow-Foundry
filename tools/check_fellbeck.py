"""All four feet must rest on ground for each livestock mesh."""
from source import fellbeck as recipe, mesh

for fn in (recipe.ram, recipe.ewe, recipe.collie):
    assert recipe.categories[fn.__name__] == "animal"
    mesh.faces.clear()
    fn()
    ground = {(x > 0,y > 0) for face,_ in mesh.faces for x,y,z in face if abs(z)<1e-6}
    assert len(ground)==4, fn.__name__
    print(fn.__name__, "four ground contacts")
