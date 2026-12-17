extends SceneTree

func _initialize():
    call_deferred("capture")

func capture():
    var demo = load("res://market.tscn").instantiate()
    root.add_child(demo)
    var camera = demo.get_node("Camera")
    for view in ["front", "back", "detail"]:
        if view == "back":
            camera.position = Vector3(-6, 5, -10)
            camera.look_at(Vector3(0, 1, 0))
        elif view == "detail":
            camera.position = Vector3(-1, 2, 5)
            camera.look_at(Vector3(0, 1.15, .4))
            camera.size = 1.9
        await RenderingServer.frame_post_draw
        var result = root.get_texture().get_image().save_png("res://" + view + ".png")
        if result != OK:
            quit(1)
            return
    quit()
