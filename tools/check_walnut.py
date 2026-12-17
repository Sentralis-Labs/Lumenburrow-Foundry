"""Add a step-up sweep to a temporary copy of the normal import fixture."""
from pathlib import Path
from source.walnut import proxies
treads=proxies["flight"]
assert len(treads)==8
for j,p in enumerate(treads):
    assert abs(p["center"][1]+p["size"][1]/2-.16*(j+1))<1e-6
    assert abs(p["center"][2]-(3.5-j)*.36)<1e-6
    assert p["size"][2]==.36

sweep="""    var start = Vector3(0,.914,1.764)
    for k in range(8):
        for delta in [Vector3(0,.16,0), Vector3(0,0,-.36)]:
            body.transform = Transform3D(Basis.IDENTITY,start)
            body.motion = delta
            if not space.intersect_shape(body).is_empty() or space.cast_motion(body)[0] < .999:
                print("Blocked at step ",k+1)
                quit(8)
                return
            start += delta
        var down = PhysicsRayQueryParameters3D.create(start,start+Vector3(0,-1,0))
        var hit = space.intersect_ray(down)
        if hit.is_empty() or abs(hit.position.y - .16*(k+1))>.002:
            quit(9)
            return
    print("All eight steps supported and clear")
"""
src = Path("engines/godot/collection.gd")
body = src.read_text()
mark = '    print("Verified "'
assert body.count(mark)==1
src.with_name("walnut_walk.gd").write_text(body.replace(mark,sweep+mark))
