extends SceneTree

func _initialize():
    call_deferred("verify")

func vec(v):
    return Vector3(v[0],v[1],v[2])

func model(path, r):
    var doc = GLTFDocument.new()
    var state = GLTFState.new()
    if doc.append_from_file(path,state) != OK:
        return "import"
    var scene = doc.generate_scene(state)
    if not scene:
        return "instantiate"
    root.add_child(scene)
    var meshes = scene.find_children("*","MeshInstance3D",true,false)
    if scene is MeshInstance3D:
        meshes.append(scene)
    var error = ""
    if meshes.size() != 1 or not meshes[0].mesh or meshes[0].mesh.get_surface_count() != 1:
        error = "surface"
    else:
        var mesh = meshes[0].mesh
        var bounds = mesh.get_aabb()
        var arrays = mesh.surface_get_arrays(0)
        if bounds.size.distance_to(vec(r.dimensions_m)) > .001 or bounds.position.distance_to(vec(r.bounds_m[0])) > .001:
            error = "dimensions or origin"
        elif not meshes[0].global_transform.is_equal_approx(Transform3D.IDENTITY):
            error = "orientation"
        elif not mesh.surface_get_material(0) or not arrays[Mesh.ARRAY_COLOR] or not arrays[Mesh.ARRAY_TEX_UV]:
            error = "material"
        else:
            for proxy in r.collision_boxes_m:
                var shape = BoxShape3D.new()
                shape.size = vec(proxy["size"])
                if not shape.size.is_equal_approx(vec(proxy["size"])) or not vec(proxy.center).is_finite():
                    error = "collision dimensions"
    scene.free()
    return error

var sheet_path = ""
var sheet = Image.new()

func pixel(path, r):
    var img = Image.new()
    if img.load(path) != OK:
        return "decode"
    var rect = Rect2i(r.region[0],r.region[1],r.region[2],r.region[3])
    if img.get_size() != rect.size:
        return "dimensions"
    var atlas_path = path.get_base_dir().path_join("atlas.png")
    if atlas_path != sheet_path:
        if sheet.load(atlas_path) != OK:
            return "atlas"
        sheet.convert(Image.FORMAT_RGBA8)
        sheet_path = atlas_path
    img.convert(Image.FORMAT_RGBA8)
    if img.get_data() != sheet.get_region(rect).get_data():
        return "region pixels"
    return ""

func sweep(space, x, radius, height, reverse=false):
    var query = PhysicsShapeQueryParameters3D.new()
    query.shape = CapsuleShape3D.new()
    query.shape.radius = radius
    query.shape.height = height
    var z = -1 if reverse else 1
    query.transform = Transform3D(Basis.IDENTITY,Vector3(x, height/2.0+.01, z))
    query.motion = Vector3(0,0,-2*z)
    return space.intersect_shape(query).is_empty() and space.cast_motion(query)[0] >= .999

func doorway(records):
    var door = records["timbercross.doorway"]
    var wall = records["timbercross.wall"]
    var offset = vec(door.sockets_m.right)-vec(wall.sockets_m.left)
    var body = StaticBody3D.new()
    root.add_child(body)
    for row in [[door,Vector3.ZERO],[wall,offset]]:
        for proxy in row[0].collision_boxes_m:
            var node = CollisionShape3D.new()
            node.shape = BoxShape3D.new()
            node.shape.size = vec(proxy["size"])
            node.position = vec(proxy.center)+row[1]
            body.add_child(node)
    await physics_frame
    await physics_frame
    var space = root.world_3d.direct_space_state
    var ok = offset.is_equal_approx(Vector3(2,0,0))
    for reverse in [true,false]:
        ok = ok and sweep(space,0,.3,1.8,reverse) and sweep(space,.27,.3,1.8,reverse)
        ok = ok and not sweep(space,.34,.3,1.8,reverse) and not sweep(space,2,.3,1.8,reverse)
        ok = ok and sweep(space,0,.2,1.2,reverse) and not sweep(space,0,.4,2.3,reverse)
    var blocker = CollisionShape3D.new()
    blocker.shape = BoxShape3D.new()
    blocker.shape.size = Vector3(.3,2,.1)
    blocker.position = Vector3(0,1,0)
    body.add_child(blocker)
    await physics_frame
    await physics_frame
    ok = ok and not sweep(space,0,.3,1.8)
    body.free()
    return ok

func verify():
    var base = OS.get_cmdline_user_args()[0]
    var records = JSON.parse_string(FileAccess.get_file_as_string(base.path_join("build/reports/engine-input.json")))
    var bad = records["cinderfair.barrel"].duplicate(true)
    bad.dimensions_m[0] += .1
    if model(base.path_join(bad.file),bad) != "dimensions or origin":
        quit(9)
        return
    var shifted = records["saltspur.maw"].duplicate(true)
    shifted.region[0] += 1
    if pixel(base.path_join(shifted.file),shifted) != "region pixels":
        quit(10)
        return
    var results = {}
    var failures = 0
    for key in records:
        var record = records[key]
        var path = base.path_join(record.file)
        var issue = model(path, record) if path.ends_with(".glb") else pixel(path, record)
        if issue != "":
            failures += 1
            if failures <= 5:
                print("ISSUE ",key," ",issue)
        results[key] = issue
    if not (await doorway(records)):
        results["timbercross.doorway"] += " doorway sweep failed"
        print("ISSUE doorway sweep")
        failures += 1
    else:
        print("QUALITY doorway, wall, near edges, two directions and injected blocker passed")
    var file = FileAccess.open(base.path_join("build/engine-results.json"),FileAccess.WRITE)
    file.store_string(JSON.stringify(results))
    file.close()
    print("QUALITY Godot ",results.size()," assets, ",failures," issues")
    quit(0 if failures == 0 and results.size() > 0 else 1)
