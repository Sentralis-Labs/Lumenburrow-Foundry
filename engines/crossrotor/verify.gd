extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var line=load("res://line.gd").new()
    root.add_child(line)
    if not line.setup(OS.get_cmdline_user_args()[1]):
        quit(1)
        return
    var space=root.world_3d.direct_space_state
    var q=PhysicsShapeQueryParameters3D.new()
    q.shape=CapsuleShape3D.new()
    q.shape.radius=0.27
    q.shape.height=1.8
    for i in range(4):
        for phase in [0.5,1.5,2.5,3.5]:
            line.advance(i*4+phase)
            await physics_frame
            await physics_frame
            for j in range(4):
                var d=Vector3.RIGHT.rotated(Vector3.UP,j*PI/2)
                var clear=phase==0.5 and (i+j)%2==0
                q.transform=Transform3D(Basis.IDENTITY,d*4.25+Vector3.UP*1.86)
                q.motion=d*(-8.5)
                if (space.cast_motion(q)[0]>0.999)!=clear:
                    push_error("Gate mismatch "+str([i,phase,j]))
                    quit(2)
                    return
                if clear:
                    for k in range(68):
                        var p=d*((k+0.5)/8.0-4.25)
                        var hit=space.intersect_ray(PhysicsRayQueryParameters3D.create(p+Vector3.UP*2,p))
                        if hit.is_empty() or abs(hit.position.y-0.875)>0.001:
                            quit(3)
                            return
    print("Verified 64 entry sweeps and 544 deck samples")
    quit()
