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
    quit(0 if seen.size() == 12 else 4)
