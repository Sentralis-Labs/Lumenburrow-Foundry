extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var atlas = load("res://atlas.png")
    if not atlas or atlas.get_size() != Vector2(128,128):
        quit(1)
        return
    var data = JSON.parse_string(FileAccess.get_file_as_string("res://meadowflight.json"))
    var actors = []
    var original = Image.load_from_file("res://atlas.png")
    var background = ColorRect.new()
    background.size = Vector2(768,768)
    background.color = Color("badabc")
    root.add_child(background)
    for key in data:
        var rec = data[key]
        var row = int(rec.region[1])/32
        var strip = Image.load_from_file("res://" + rec.subcategory + ".png")
        var frames = SpriteFrames.new()
        frames.set_animation_loop("default",true)
        frames.set_animation_speed("default",rec.animation.fps)
        for i in range(4):
            var area = Rect2i(i*32,row*32,32,32)
            var imported = atlas.get_image().get_region(area)
            for y in range(32):
                for x in range(32):
                    var a = strip.get_pixel(i*32+x,y)
                    var b = imported.get_pixel(x,y)
                    if a.a != b.a or (a.a>0 and a!=b):
                        quit(2)
                        return
            var tex = AtlasTexture.new()
            tex.atlas = atlas
            tex.region = area
            tex.filter_clip = true
            frames.add_frame("default",tex)
        var actor = AnimatedSprite2D.new()
        actor.sprite_frames = frames
        actor.position = Vector2(96,row*192+96)
        actor.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
        actor.scale = Vector2(6,6)
        root.add_child(actor)
        actors.append(actor)
        actor.play("default")
    var looped = [false,false,false,false]
    for i in range(4):
        actors[i].animation_looped.connect(func(): looped[i] = true)
    await create_timer(1.5).timeout
    if looped.has(false):
        quit(3)
        return
    for actor in actors:
        actor.stop()
        for i in range(1,4):
            var copy = AnimatedSprite2D.new()
            copy.sprite_frames = actor.sprite_frames
            copy.position = actor.position + Vector2(i*192,0)
            copy.scale = actor.scale
            copy.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
            root.add_child(copy)
            copy.frame = i
    await process_frame
    await RenderingServer.frame_post_draw
    var view = root.get_texture().get_image()
    if view.get_size() != Vector2i(768,768):
        quit(4)
        return
    for y in range(128):
        for x in range(128):
            var a = original.get_pixel(x,y)
            if a.a==0:
                a = Color("badabc")
            var b = view.get_pixel(x*6+3,y*6+3)
            if max(abs(a.r-b.r),abs(a.g-b.g),abs(a.b-b.b))>.012:
                push_error("Frame mismatch at "+str(Vector2i(x,y))+" expected "+str(a)+" got "+str(b))
                quit(5)
                return
    print("Verified four animated loops and sixteen rendered frames")
    quit(view.save_png("res://meadowflight-v0.1.0-showcase.png"))
