extends SceneTree

func _initialize():
    var scene = load("res://market.tscn")
    if not scene:
        quit(1)
        return
    var demo = scene.instantiate()
    root.add_child(demo)
    var seen = {}
    for node in demo.find_children("*", "MeshInstance3D", true, false):
        if node.name == "Ground":
            continue
        if not node.mesh or node.mesh.get_surface_count() != 1:
            quit(2)
            return
        var arrays = node.mesh.surface_get_arrays(0)
        if not arrays[Mesh.ARRAY_COLOR] or not arrays[Mesh.ARRAY_TEX_UV]:
            quit(3)
            return
        seen[node.mesh] = true
    print("Unique market meshes loaded: ", seen.size())
    if seen.size() != 14:
        quit(4)
        return
    await physics_frame
    await physics_frame
    var space = demo.get_world_3d().direct_space_state
    var count = 0
    for shape in demo.find_children("*", "CollisionShape3D", true, false):
        var query = PhysicsPointQueryParameters3D.new()
        query.position = shape.global_position
        var hits = space.intersect_point(query)
        if hits.size() != 1 or hits[0].collider != shape.get_parent():
            push_error("Missing or overlapping collision at " + str(shape.get_path()))
            quit(5)
            return
        count += 1
    print("Verified collision shapes: ", count)
    if count != 22:
        quit(6)
        return
    for sample in [[0, .38, .94], [1.96, .68, .70], [-1.93, .28, .95],
                   [-2.6, 1.6, .495], [4, 3, 0.0], [3.1, 1.47, 1.23], [3.41, 2.75, .47], [2.28, -1.39, 1.04]]:
        var point = Vector3(sample[0], 0, sample[1])
        var ray = PhysicsRayQueryParameters3D.create(point + Vector3.UP * 1.9, point + Vector3.DOWN)
        var hit = space.intersect_ray(ray)
        if hit.is_empty() or abs(hit.position.y - sample[2]) > .002:
            push_error("Wrong surface height at " + str(point))
            quit(7)
            return
    var capsule = CapsuleShape3D.new()
    capsule.height = 1.8
    capsule.radius = .3
    var body = PhysicsShapeQueryParameters3D.new()
    body.shape = capsule
    for sample in [[3.1, 1.47, true], [4.3, 1.47, false], [0, -.6, false], [0, .38, true], [1.28, -.62, true],
                   [2.28, -1.39, true], [2.57, -2.66, true], [3.22, -2.66, false]]:
        body.transform = Transform3D(Basis.IDENTITY, Vector3(sample[0], .91, sample[1]))
        if (not space.intersect_shape(body).is_empty()) != sample[2]:
            push_error("Wrong capsule clearance at " + str(sample))
            quit(8)
            return
    print("Surface and player clearance probes passed")
    quit()
