extends SceneTree

func _initialize():
    call_deferred("check")

func check():
    for slug in ["runner","clerk"]:
        var doc = GLTFDocument.new()
        var state = GLTFState.new()
        if doc.append_from_file("res://"+slug+".glb",state) != OK:
            quit(2)
            return
        var scene=doc.generate_scene(state)
        root.add_child(scene)
        var bones=scene.find_children("*","Skeleton3D",true,false)[0]
        var player=scene.find_children("*","AnimationPlayer",true,false)[0]
        var skin=scene.find_children("*","MeshInstance3D",true,false)[0]
        if bones.get_bone_count()!=16 or skin.skin.get_bind_count()!=16:
            quit(3)
            return
        for clip in ["idle","walk"]:
            if not player.has_animation(clip):
                quit(4)
                return
            player.play(clip)
            for i in range(32):
                player.seek(i/32.0,true)
                player.advance(0)
                bones.force_update_all_bone_transforms()
                var parcel=bones.get_bone_global_pose(bones.find_bone("parcel")).origin
                var high=0.0
                for s in ["L","R"]:
                    var shoe=bones.get_bone_global_pose(bones.find_bone("boot"+s))
                    var hand=bones.get_bone_global_pose(bones.find_bone("hand"+s))
                    var delta=hand.origin-parcel
                    var phase=fposmod(i/32.0 + (0.5 if s=="R" else 0.0),1.0)
                    var lift=0.095*pow(sin(TAU*phase),2) if clip=="walk" and phase>0.5 else 0.0
                    var stride=0.0
                    if clip=="walk":
                        stride=0.167-0.668*phase if phase<=0.5 else -0.167*cos(TAU*(phase-0.5))
                    if abs(shoe.origin.z-stride)>0.003 or abs(shoe.origin.y-0.12-lift)>0.003 or shoe.basis.y.dot(Vector3.UP)<0.999 or abs(abs(delta.x)-0.257)>0.001 or abs(delta.z+0.026)>0.001 or abs(delta.y+0.005)>0.001:
                        print("Fitting mismatch ",slug,clip,i,s,shoe.origin,delta)
                        quit(5)
                        return
        print("Verified ",slug," grip and boot height for 64 poses")
        scene.free()
    quit(0)
