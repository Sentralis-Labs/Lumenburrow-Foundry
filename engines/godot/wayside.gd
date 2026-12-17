extends SceneTree

func _initialize():
    call_deferred("verify")

func vec(values):
    return Vector3(values[0], values[1], values[2])

func verify():
    var folder = OS.get_cmdline_user_args()[0]
    var records = JSON.parse_string(FileAccess.get_file_as_string(folder.path_join("wayside.json")))
    var layout = JSON.parse_string(FileAccess.get_file_as_string(folder.path_join("layout.json")))
    var rails = []
    var proxies = []
    for slug in ["direction-post", "hitching-rail", "water-trough"]:
        var record = records["wayside." + slug]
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
            if slug == "hitching-rail":
                rails.append(body)
        scene.free()
        print("Wayside GLB loaded: ", slug)
    var ends = records["wayside.hitching-rail"].sockets_m
    if rails.size() != 2 or rails[0].to_global(vec(ends.right)).distance_to(rails[1].to_global(vec(ends.left))) > .001:
        push_error("Hitching rail sockets do not meet")
        quit(6)
        return
    await physics_frame
    await physics_frame
    var space = root.world_3d.direct_space_state
    for proxy in proxies:
        var point = PhysicsPointQueryParameters3D.new()
        point.position = proxy.global_position
        var hits = space.intersect_point(point)
        if hits.size() != 1 or hits[0].collider != proxy.get_parent():
            push_error("Unexpected collision at " + str(point.position))
            quit(7)
            return
    var player = PhysicsShapeQueryParameters3D.new()
    player.shape = CapsuleShape3D.new()
    player.shape.height = 1.8
    player.shape.radius = .3
    for x in [-.7, 0, .7]:
        player.transform = Transform3D(Basis.IDENTITY, Vector3(x, .91, 3))
        player.motion = Vector3(0, 0, -7)
        if space.cast_motion(player)[0] < 1:
            push_error("Two-meter route blocked")
            quit(8)
            return
    for point in [Vector3(1.35,.91,1.65), Vector3(-1.5,.91,0), Vector3(2,.91,-.68)]:
        player.motion = Vector3.ZERO
        player.transform = Transform3D(Basis.IDENTITY, point)
        if space.intersect_shape(player).is_empty():
            quit(9)
            return
    print("Verified ", proxies.size(), " proxies, rail snap, three route sweeps and three blockers")
    quit()
