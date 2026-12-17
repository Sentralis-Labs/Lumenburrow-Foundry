extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var texture = load("res://atlas.png")
    if not texture or texture.get_size() != Vector2(256,32):
        quit(1)
        return
    var opaque = 0
    var names = ["meadow","track","bend","fork","crossing","turnout","steps","pond"]
    var atlas = texture.get_image()
    for i in range(8):
        var original = Image.load_from_file("res://" + names[i] + ".png")
        if not original or original.get_size() != Vector2i(32,32):
            quit(2)
            return
        var region = Rect2i(i*32,0,32,32)
        var imported = atlas.get_region(region)
        for x in range(32):
            for y in range(32):
                var pixel = original.get_pixel(x,y)
                var seen = imported.get_pixel(x,y)
                if pixel.a > 0:
                    opaque += 1
                if seen.a != pixel.a or (pixel.a > 0 and seen != pixel):
                    push_error("Atlas mismatch in " + names[i])
                    quit(3)
                    return
    var cells = JSON.parse_string(FileAccess.get_file_as_string("res://map.json"))
    for i in range(48):
        var tile = Sprite2D.new()
        tile.texture = texture
        tile.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
        tile.region_enabled = true
        tile.region_rect = Rect2(int(cells[i][0])*32,0,32,32)
        tile.region_filter_clip_enabled = true
        tile.scale = Vector2(4,4)
        tile.rotation = float(cells[i][1])*PI/2
        tile.position = Vector2(64+(i%8)*128,64+floori(i/8.0)*128)
        root.add_child(tile)
    await RenderingServer.frame_post_draw
    var frame = root.get_texture().get_image()
    var expected = Image.load_from_file("res://reference.png")
    if frame.get_size() != Vector2i(1024,768):
        quit(4)
        return
    for y in range(768):
        for x in range(1024):
            var a = expected.get_pixel(x>>2,y>>2)
            var b = frame.get_pixel(x,y)
            if max(abs(a.r-b.r),abs(a.g-b.g),abs(a.b-b.b)) > .012:
                push_error("Tile mismatch at " + str(Vector2i(x,y)))
                quit(5)
                return
    print("Verified eight tiles and all rotated cells in the 4x route view")
    quit(frame.save_png("res://oldroad-v0.1.0-showcase.png"))
