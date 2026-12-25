extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var atlas = load("res://crew.png")
    if not atlas or atlas.get_size() != Vector2(256,96):
        quit(1)
        return
    var data = JSON.parse_string(FileAccess.get_file_as_string("res://moorwick.json"))
    var actors = []
    var original = Image.load_from_file("res://crew.png")
    var background = ColorRect.new()
    background.size = Vector2(1536,576)
    background.color = Color("badabc")
    root.add_child(background)
    for row in range(3):
        var key = "moorwick.cutter" if row==0 else "moorwick.carrier"
        var rec = data[key].animations[["cut","lift","carry"][row]]
        if rec.frames!=8 or rec.region[1]!=row*32 or rec.anchor[0]!=16 or rec.anchor[1]!=28 or not rec.loop:
            quit(6)
            return
        var frames = SpriteFrames.new()
        frames.set_animation_loop("default",true)
        frames.set_animation_speed("default",rec.fps)
        for i in range(8):
            var area = Rect2i(i*32,row*32,32,32)
            var imported = atlas.get_image().get_region(area)
            for y in range(32):
                for x in range(32):
                    var a = original.get_pixel(i*32+x,row*32+y)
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
    var looped = [false,false,false]
    for i in range(3):
        actors[i].animation_looped.connect(func(): looped[i] = true)
    await create_timer(1.5).timeout
    if looped.has(false):
        quit(3)
        return
    for actor in actors:
        actor.stop()
        for i in range(1,8):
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
    if view.get_size() != Vector2i(1536,576):
        quit(4)
        return
    for y in range(96):
        for x in range(256):
            var a = original.get_pixel(x,y)
            if a.a==0:
                a = Color("badabc")
            var b = view.get_pixel(x*6+3,y*6+3)
            if max(abs(a.r-b.r),abs(a.g-b.g),abs(a.b-b.b))>.012:
                push_error("Frame mismatch at "+str(Vector2i(x,y))+" expected "+str(a)+" got "+str(b))
                quit(5)
                return
    print("Verified three animated loops and 24 rendered frames")
    quit(view.save_png("res://moorwick-crew-v0.1.0-showcase.png"))
