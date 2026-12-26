extends SceneTree

func _initialize():
    call_deferred("check")

func check():
    var rig = load("res://room.tscn").instantiate()
    root.add_child(rig)
    rig.set_process(false)
    await process_frame
    for i in range(3):
        for j in range(15):
            for k in range(15):
                var degrees = j * 52.0 / 14
                var travel = k * 2.1 / 14
                rig.pose(degrees, travel, i)
                var axis = Vector3.RIGHT.rotated(Vector3.BACK, deg_to_rad(degrees))
                var pin = rig.attachments[i].to_global(Vector3(-0.484,0.466,0))
                var goal = Vector3(-1.403,1.744,0) + axis * (3.522 + travel)
                if pin.distance_to(goal) > 0.0001 or not rig.wrist.global_basis.is_equal_approx(Basis.IDENTITY):
                    quit(2)
                    return
                for t in range(3):
                    if rig.attachments[t].visible != (t == i):
                        quit(3)
                        return
    rig.pose(20,1.2,1)
    await RenderingServer.frame_post_draw
    if root.get_texture().get_image().save_png("res://handler.png") != OK:
        quit(4)
        return
    print("Verified 675 telehandler poses")
    quit()
