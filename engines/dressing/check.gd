extends SceneTree

func _initialize():
    call_deferred("check")

func check():
    var room = load("res://room.tscn").instantiate()
    root.add_child(room)
    await process_frame
    for actor in range(2):
        var bones = room.actors[actor][0]
        var player = room.actors[actor][1]
        for choice in range(6):
            for slot in range(2):
                if not room.equip(actor, slot, choice):
                    quit(2)
                    return
            for clip in ["idle", "walk"]:
                player.play(clip)
                player.speed_scale = 0.0
                for i in range(16):
                    player.seek(i/16.0, true)
                    player.advance(0)
                    bones.force_update_all_bone_transforms()
                    await process_frame
                    for slot in range(2):
                        var socket = room.sockets[actor][slot]
                        var joint = bones.find_bone(["head", "parcel"][slot])
                        var pose = bones.global_transform * bones.get_bone_global_pose(joint)
                        if socket.get_child_count() != 1 or not pose.is_equal_approx(socket.global_transform):
                            print("Wrong socket ", actor, slot, choice, clip, i)
                            quit(3)
                            return
                        var item = socket.get_child(0)
                        var relative = pose.affine_inverse() * item.global_transform
                        var mount = [Vector3(0,.325,.209), Vector3(0,.366,.191)][actor] if slot == 0 else Vector3(0,.159 if actor == 0 else .09,.004)
                        var expected = Basis(Vector3.RIGHT, PI/2) * .085 if slot == 0 else Basis.IDENTITY * .16
                        if not relative.origin.is_equal_approx(mount) or not relative.basis.is_equal_approx(expected):
                            quit(4)
                            return
                        var mesh = item.find_children("*", "MeshInstance3D", true, false)[0]
                        var bounds = (pose.affine_inverse() * mesh.global_transform) * mesh.get_aabb()
                        if slot == 1 and (abs(bounds.position.y - mount.y) > .0001 or bounds.size.x > .39 or bounds.size.z > .25):
                            quit(5)
                            return
                        if slot == 0 and (abs(bounds.position.z - mount.z) > .0001 or bounds.size.x > .17 or bounds.size.y > .102):
                            quit(6)
                            return
        for slot in range(2):
            room.equip(actor, slot, -1)
            if room.sockets[actor][slot].get_child_count() != 0:
                quit(7)
                return
    for actor in range(2):
        room.equip(actor, 0, actor)
        room.equip(actor, 1, 3 + actor)
    await process_frame
    await RenderingServer.frame_post_draw
    if root.get_texture().get_image().save_png("res://fitting.png") != OK:
        quit(8)
        return
    print("Verified 768 animated socket samples and cleared all slots")
    quit(0)
