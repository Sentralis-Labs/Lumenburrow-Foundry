extends SceneTree

func _initialize():
    var folder = OS.get_cmdline_user_args()[0]
    for slug in ["direction-post", "hitching-rail", "water-trough"]:
        var doc = GLTFDocument.new()
        var state = GLTFState.new()
        if doc.append_from_file(folder.path_join(slug + ".glb"), state) != OK:
            quit(1)
            return
        var scene = doc.generate_scene(state)
        if not scene:
            quit(2)
            return
        var meshes = scene.find_children("*", "MeshInstance3D", true, false)
        if scene is MeshInstance3D:
            meshes.append(scene)
        if meshes.size() != 1 or not meshes[0].mesh or meshes[0].mesh.get_surface_count() != 1:
            quit(3)
            return
        var arrays = meshes[0].mesh.surface_get_arrays(0)
        if not arrays[Mesh.ARRAY_COLOR] or not arrays[Mesh.ARRAY_TEX_UV]:
            quit(4)
            return
        print("Wayside GLB loaded: ", slug)
        scene.free()
    quit()
