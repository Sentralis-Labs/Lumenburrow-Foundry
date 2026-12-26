extends SceneTree

func _initialize():
    call_deferred("check")

func occupied(room):
    var space = room.get_world_3d().direct_space_state
    var ray = PhysicsRayQueryParameters3D.create(Vector3(0,.55,2),Vector3(0,.55,-2))
    return space.intersect_ray(ray)

func check():
    var room = load("res://room.tscn").instantiate()
    root.add_child(room)
    room.set_physics_process(false)
    for i in range(6):
        room.reload(i)
        await physics_frame
        await physics_frame
        if occupied(room).get("collider") != room.load_body or room.scraps.get_child_count():
            quit(2)
            return
        room.start()
        var low = 2.0
        for tick in range(148):
            room._physics_process(1.0/60)
            low = minf(low,room.piston.position.y)
            if low < .4999 or room.piston.position.y > 2.0001:
                quit(3)
                return
            if room.broken and room.direction == -1:
                for bit in room.scraps.get_children():
                    if bit.position.y + bit.mesh.size.y / 2 > room.piston.position.y + .0001:
                        quit(4)
                        return
        await physics_frame
        await physics_frame
        var parts = room.scraps.get_child_count()
        if parts != [17,12,12,12,12,9][i] or is_instance_valid(room.load_body) or not occupied(room).is_empty() or low != .5 or room.piston.position.y != 2.0:
            print("Cycle failure ", i, parts, low, room.piston.position.y)
            quit(5)
            return
        for bit in room.scraps.get_children():
            if abs(bit.position.y - bit.mesh.size.y*.5 - room.BED) > .0001:
                quit(9)
                return
        room.start()
        room._physics_process(2.1)
        if room.direction != 0 or room.scraps.get_child_count():
            quit(6)
            return
    room.reload(0)
    room.start()
    room._physics_process(.6)
    room.reload(1)
    if room.broken or room.direction or room.scraps.get_child_count():
        quit(7)
        return
    room.reload(0)
    await process_frame
    await RenderingServer.frame_post_draw
    if root.get_texture().get_image().save_png("res://press.png") != OK:
        quit(8)
        return
    print("Verified six press cycles, clearance, reset and debris cleanup")
    quit(0)
