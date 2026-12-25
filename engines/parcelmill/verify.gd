extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var line=load("res://line.gd").new()
    root.add_child(line)
    if not line.setup(OS.get_cmdline_user_args()[1]):
        quit(1)
        return
    for step in range(11):
        line.lift(step/10.0)
        await physics_frame
        await physics_frame
        if line.blocked(Vector3(-0.861,1.056,0)) != (step<=5):
            push_error("Gate clearance at step "+str(step))
            quit(2)
            return
    for direction in [-1,1]:
        line.side=direction
        var previous=Vector3(-3.38,1.056,0)
        for tick in range(131):
            line.update_line(tick/20.0)
            await physics_frame
            var at=line.freight.position
            if at.distance_to(previous)>0.07 or line.blocked(at) or at.y-0.155<line.height(at.z):
                push_error("Transfer failure at "+str(tick))
                quit(3)
                return
            previous=at
        if previous.distance_to(Vector3(0,0.556,direction*3))>0.001:
            quit(4)
            return
    print("Verified eleven gate positions and 262 parcel positions across both routes")
    quit(0)
