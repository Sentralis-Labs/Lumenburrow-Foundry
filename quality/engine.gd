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

func check_lods(base, records):
    var instance = MeshInstance3D.new()
    root.add_child(instance)
    var body = StaticBody3D.new()
    root.add_child(body)
    var box = CollisionShape3D.new()
    body.add_child(box)
    box.shape = BoxShape3D.new()
    var record = records["cinderfair.barrel"]
    var proxy = record.collision_boxes_m[0]
    box.shape.size = vec(proxy["size"])
    box.position = vec(proxy.center)
    var before = box.shape.get_rid()
    var levels = []
    for level in range(3):
        var path = base.path_join("build/reports/lod/barrel-%d.glb" % level)
        if model(path,record) != "":
            return false
        var doc = GLTFDocument.new()
        var state = GLTFState.new()
        if doc.append_from_file(path,state) != OK:
            return false
        var scene = doc.generate_scene(state)
        var target = scene if scene is MeshInstance3D else scene.find_child("*",true,false)
        var meshes = scene.find_children("*","MeshInstance3D",true,false)
        if not meshes.is_empty():
            target = meshes[0]
        if not target is MeshInstance3D:
            return false
        levels.append(target.mesh)
        scene.free()
    for distance in [0,8,24,40,12,2]:
        instance.mesh = levels[2 if distance >= 24 else (1 if distance >= 8 else 0)]
        if not instance.transform.is_equal_approx(Transform3D.IDENTITY) or box.shape.get_rid() != before:
            return false
        if instance.get_aabb().size.distance_to(vec(record.dimensions_m)) > .001:
            return false
    instance.free()
    body.free()
    print("QUALITY barrel distance switches retained pivot, bounds and proxy")
    return true

# A single explicitly paired, unrotated 2 m barrier fixture.
func barrier(records):
    var rail = records["wayside.hitching-rail"]
    var fence = records["cinderfair.fence"]
    var shift = vec(rail.sockets_m.right)-vec(fence.sockets_m.left)
    if not shift.is_equal_approx(Vector3(2,0,0)):
        return false
    var body = StaticBody3D.new()
    root.add_child(body)
    for pair in [[rail,Vector3.ZERO],[fence,shift]]:
        for box in pair[0].collision_boxes_m:
            var node = CollisionShape3D.new()
            node.shape = BoxShape3D.new()
            node.shape.size = vec(box["size"])
            node.position = vec(box.center)+pair[1]
            body.add_child(node)
    await physics_frame
    await physics_frame
    var ok = true
    var space = root.world_3d.direct_space_state
    for reverse in [false,true]:
        for x in [0,.99,1,1.01,2]:
            ok = ok and not sweep(space,x,.3,1.8,reverse)
        for x in [-1.35,3.35]:
            ok = ok and sweep(space,x,.3,1.8,reverse)
    body.free()
    return ok

# Check physical support under a step controller, separately from continuous ramps.
func supported(space, x, z, height):
    var ray = PhysicsRayQueryParameters3D.create(Vector3(x,2,z),Vector3(x,-1,z))
    var hit = space.intersect_ray(ray)
    if height < 0:
        return hit.is_empty()
    return not hit.is_empty() and abs(hit.position.y-height) < .002 and hit.normal.y > .999

func stair_route(space, reverse):
    var stations = []
    for i in range(6):
        stations.append(Vector2(3.947-i*.354,(i+1)*.136))
    stations.append(Vector2(1.823,.816))
    stations.append(Vector2(-1.569,.816))
    if reverse:
        stations.reverse()
    for x in [-.88,0,.88]:
        var previous = null
        for station in stations:
            for offset in [-.15,0,.15]:
                if not supported(space,x,station.x+offset,station.y):
                    return false
            if previous != null:
                if abs(previous.y-station.y) > .137:
                    return false
                var query = PhysicsShapeQueryParameters3D.new()
                query.shape = CapsuleShape3D.new()
                query.shape.radius = .16
                query.shape.height = 1.8
                # Lift to the higher support before moving across each joint.
                var y = max(previous.y,station.y)+.92
                query.transform = Transform3D(Basis.IDENTITY,Vector3(x,y,previous.x))
                query.motion = Vector3(0,0,station.x-previous.x)
                if not space.intersect_shape(query).is_empty() or space.cast_motion(query)[0] < .999:
                    return false
            previous = station
    return true

func staircase(records, omit):
    var body = StaticBody3D.new()
    root.add_child(body)
    var stairs = records["galeperch.stairs"].collision_boxes_m
    var landing = records["galeperch.landing"].collision_boxes_m
    for i in range(stairs.size()+landing.size()):
        if i == omit:
            continue
        var box = stairs[i] if i < stairs.size() else landing[i-stairs.size()]
        var node = CollisionShape3D.new()
        node.shape = BoxShape3D.new()
        node.shape.size = vec(box["size"])
        node.position = vec(box.center)
        if i < stairs.size():
            node.position.z += 3.062
        body.add_child(node)
    await physics_frame
    await physics_frame
    var space = root.world_3d.direct_space_state
    var ok = stair_route(space,false) and stair_route(space,true)
    for x in [-1.25,1.25]:
        ok = ok and supported(space,x,3,-1)
    ok = ok and supported(space,0,4.18,-1) and supported(space,0,-2.06,-1)
    body.free()
    return ok

func verify():
    var base = OS.get_cmdline_user_args()[0]
    var records = JSON.parse_string(FileAccess.get_file_as_string(base.path_join("build/reports/engine-input.json")))
    if not check_lods(base,records):
        quit(11)
        return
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
    if not (await barrier(records)):
        results["wayside.hitching-rail"] += " joined barrier failed"
        failures += 1
    else:
        print("QUALITY rail and fence center, seam and outer approaches passed")
    if not (await staircase(records,-1)) or (await staircase(records,2)):
        results["galeperch.stairs"] += " tread support or negative control failed"
        failures += 1
    else:
        print("QUALITY six risers, landing, side drops, forward and reverse sweeps and missing tread passed")
    var file = FileAccess.open(base.path_join("build/engine-results.json"),FileAccess.WRITE)
    file.store_string(JSON.stringify(results))
    file.close()
    print("QUALITY Godot ",results.size()," assets, ",failures," issues")
    quit(0 if failures == 0 and results.size() > 0 else 1)
