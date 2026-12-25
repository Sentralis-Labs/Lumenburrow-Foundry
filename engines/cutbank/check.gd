extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var dir=OS.get_cmdline_user_args()[0]
    var layout=JSON.parse_string(FileAccess.get_file_as_string(dir+"/layout.json")).objects
    var catalog=JSON.parse_string(FileAccess.get_file_as_string(dir+"/cutbank.json"))
    for slug in layout:
        for place in layout[slug]:
            var b=StaticBody3D.new()
            b.position=Vector3(place[0],place[2],-place[1])
            root.add_child(b)
            for box in catalog["cutbank."+slug].collision_boxes_m:
                var c=CollisionShape3D.new()
                c.shape=BoxShape3D.new()
                c.shape.size=Vector3(box.size[0],box.size[1],box.size[2])
                c.position=Vector3(box.center[0],box.center[1],box.center[2])
                b.add_child(c)
    await physics_frame
    await physics_frame
    var space=root.world_3d.direct_space_state
    var q=PhysicsShapeQueryParameters3D.new()
    q.shape=CapsuleShape3D.new()
    q.shape.height=1.8
    q.shape.radius=0.30
    for i in range(128):
        var x=-4.0+(i+0.5)/16
        var h=minf(floor(i/4.0)+1,16)/16
        var hit=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,2,-3),Vector3(x,-0.1,-3)))
        if hit.is_empty() or abs(hit.position.y-h)>0.001:
            print("Floor mismatch ",i," X ",x," got ",hit," expected ",h)
            quit(1)
            return
        q.transform=Transform3D(Basis.IDENTITY,Vector3(x,h+1.0,-3))
        # The retaining end begins at X=4. The capsule reaches it before its center does.
        var blocked=not space.intersect_shape(q).is_empty()
        if blocked != (x+q.shape.radius>4.0):
            print("Unexpected clearance at ",i," blocked ",blocked)
            quit(2)
            return
    q.shape=BoxShape3D.new()
    q.shape.size=Vector3(2.25,2.25,1.5)
    q.transform=Transform3D(Basis.IDENTITY,Vector3(-7,1.375,0))
    q.motion=Vector3(4,0,0)
    if space.cast_motion(q)[0]<0.999:
        print("Blocked standard wagon")
        quit(3)
        return
    q.shape.size.y=3.0
    q.transform=Transform3D(Basis.IDENTITY,Vector3(-7,1.75,0))
    if space.cast_motion(q)[0]>0.9:
        print("Missed overheight wagon")
        quit(4)
        return
    print("Verified 128 haul samples, loaded wagon clearance and oversized rejection")
    quit()
