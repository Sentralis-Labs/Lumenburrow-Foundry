extends SceneTree

func _initialize():
    call_deferred("verify")

func vec(values):
    return Vector3(values[0], values[1], values[2])

func verify():
    var folder = OS.get_cmdline_user_args()[0]
    var collection = folder.get_file()
    var records = JSON.parse_string(FileAccess.get_file_as_string(folder.path_join(collection + ".json")))
    var layout = JSON.parse_string(FileAccess.get_file_as_string(folder.path_join("layout.json")))
    var height = layout.height
    var route = layout.route
    layout = layout.objects
    var proxies = []
    for slug in layout:
        var record = records[collection + "." + slug]
        var doc = GLTFDocument.new()
        var state = GLTFState.new()
        if doc.append_from_file(folder.path_join(slug + ".glb"), state) != OK:
            quit(1)
            return
        var scene = doc.generate_scene(state)
        if not scene:
            quit(2)
            return
        var meshes = scene.find_children("*", "MeshInstance3D", true, false)
        if scene is MeshInstance3D:
            meshes.append(scene)
        if meshes.size() != 1 or not meshes[0].mesh or meshes[0].mesh.get_surface_count() != 1:
            quit(3)
            return
        var arrays = meshes[0].mesh.surface_get_arrays(0)
        if not arrays[Mesh.ARRAY_COLOR] or not arrays[Mesh.ARRAY_TEX_UV]:
            quit(4)
            return
        if meshes[0].mesh.get_aabb().size.distance_to(vec(record.dimensions_m)) > .001:
            quit(5)
            return
        for placement in layout[slug]:
            var body = StaticBody3D.new()
            body.position = Vector3(placement[0],placement[2],-placement[1])
            body.rotation_degrees.y = placement[3]
            root.add_child(body)
            body.add_child(scene.duplicate())
            for box in record.collision_boxes_m:
                var proxy = CollisionShape3D.new()
                proxy.shape = BoxShape3D.new()
                proxy.shape.size = vec(box["size"])
                proxy.position = vec(box.center)
                body.add_child(proxy)
                proxies.append(proxy)
        scene.free()
        print("Imported ",slug)
    await physics_frame
    await physics_frame
    var space = root.world_3d.direct_space_state
    for shape in proxies:
        var point = PhysicsPointQueryParameters3D.new()
        point.position = shape.global_position
        var hits = space.intersect_point(point)
        if hits.size() != 1 or hits[0].collider != shape.get_parent():
            quit(6)
            return
    var body = PhysicsShapeQueryParameters3D.new()
    body.shape = CapsuleShape3D.new()
    body.shape.radius = .30
    body.shape.height = 1.8
    body.transform = Transform3D(Basis.IDENTITY,Vector3(route[0][0],height,route[0][1]))
    body.motion = Vector3(route[1][0],height,route[1][1]) - body.transform.origin
    if not space.intersect_shape(body).is_empty() or space.cast_motion(body)[0] < .999:
        quit(7)
        return
    var points = [Vector3(-1,0,2),Vector3(-1,0,-2),Vector3(1,0,-2),Vector3(1,0,2),Vector3(-1,0,2)]
    var previous = Vector3.ZERO
    var samples = 0
    for segment in range(4):
        var count = roundi(points[segment].distance_to(points[segment+1])*20)
        for step in range(count):
            var pos = points[segment].lerp(points[segment+1],(step+.5)/count)
            var hit = space.intersect_ray(PhysicsRayQueryParameters3D.create(pos+Vector3.UP*3,pos-Vector3.UP))
            if hit.is_empty() or hit.normal.y < .999:
                push_error("Missing support at "+str(pos))
                quit(10)
                return
            var expected = clampf(.5-.3*pos.z,.2,.8)
            if pos.x > 0 and abs(pos.z) < 1:
                expected = .32+.12*floor((1-pos.z)/.4)
            if abs(hit.position.y-expected) > .031 or (samples > 0 and abs(previous.y-hit.position.y) > .121):
                push_error("Trail height at "+str(pos))
                quit(11)
                return
            if samples > 0:
                var lift = Vector3.UP*(max(previous.y,hit.position.y)+1.045)
                body.transform = Transform3D(Basis.IDENTITY,Vector3(previous.x,0,previous.z)+lift)
                body.motion = pos-Vector3(previous.x,0,previous.z)
                if not space.intersect_shape(body).is_empty() or space.cast_motion(body)[0] < .999:
                    push_error("Headroom at "+str(pos))
                    quit(12)
                    return
            previous = hit.position
            samples += 1
    print(samples," trail supports and swept headroom verified")
    print("Verified ",proxies.size()," boxes and approach clearance")
    quit()
