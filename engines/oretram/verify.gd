extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var line=load("res://line.gd").new()
    root.add_child(line)
    if not line.setup(OS.get_cmdline_user_args()[1]):
        quit(1)
        return
    var car=line.wagons[0]
    var other=line.wagons[1]
    var shapes=car[1].find_children("*","MeshInstance3D",true,false)
    if car[1] is MeshInstance3D:
        shapes.append(car[1])
    if shapes.is_empty():
        quit(2)
        return
    for i in range(481):
        line.advance(i/60.0)
        var x=car[0].position.x
        if abs(x-other[0].position.x-2.5)>0.0001 or x>0.001 or x< -1.251 or car[0].position.z!=0 or other[0].position.z!=0:
            quit(3)
            return
        if (i==240 and (car[1].rotation_degrees.x<120 or car[2].visible)) or (i==0 and not car[2].visible):
            quit(4)
            return
        if i==232 and car[2].position.distance_to(Vector3(0,0.8,1.625))>0.05:
            push_error("Load missed bunker")
            quit(6)
            return
        for part in shapes:
            var bounds=part.global_transform*part.get_aabb()
            if bounds.position.y<=0.75 or bounds.position.x<x-0.751 or bounds.end.x>x+0.751:
                push_error("Frame intrusion at "+str(i))
                quit(5)
                return
    print("Verified tram spacing and hopper sweep at 481 poses")
    quit(0)
