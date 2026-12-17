extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var texture = load("res://atlas.png")
    if not texture or texture.get_size() != Vector2(512,32):
        quit(1)
        return
    var opaque = 0
    var names = ["coffer","pearl","urn","geode"]
    var atlas = texture.get_image()
    var bank = SpriteFrames.new()
    for k in range(4):
        var reveal = StringName(names[k])
        bank.add_animation(reveal)
        bank.set_animation_speed(reveal,2.0)
        bank.set_animation_loop(reveal,false)
        for step in range(4):
            var tile = AtlasTexture.new()
            tile.atlas = texture
            tile.region = Rect2((4*k+step)*32,0,32,32)
            tile.filter_clip = true
            bank.add_frame(reveal,tile)
        if bank.get_animation_loop(reveal) or bank.get_frame_count(reveal)!=4 or bank.get_animation_speed(reveal)!=2.0:
            quit(7)
            return
    var actor = AnimatedSprite2D.new()
    actor.sprite_frames = bank
    actor.offset = Vector2(0,-12)
    actor.visible = false
    root.add_child(actor)
    for reveal in names:
        actor.play(reveal)
        await actor.animation_finished
        if actor.animation!=StringName(reveal) or actor.frame!=3 or actor.is_playing():
            quit(8)
            return
    actor.queue_free()
    print("Four 2 fps reveal animations finished")
    for i in range(16):
        var original = Image.load_from_file("res://" + names[i >> 2] + ".png")
        if not original or original.get_size() != Vector2i(128,32):
            quit(2)
            return
        var region = Rect2i(i*32,0,32,32)
        var imported = atlas.get_region(region)
        for x in range(32):
            for y in range(32):
                var pixel = original.get_pixel(x+(i%4)*32,y)
                var seen = imported.get_pixel(x,y)
                if pixel.a > 0:
                    opaque += 1
                if seen.a != pixel.a or (pixel.a > 0 and seen != pixel):
                    push_error("Atlas mismatch in " + names[i >> 2])
                    quit(3)
                    return
        for scale_factor in [1,4]:
            for row in [0,1]:
                var sprite = Sprite2D.new()
                sprite.texture = texture
                sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
                sprite.region_enabled = true
                sprite.region_rect = region
                sprite.region_filter_clip_enabled = true
                sprite.scale = Vector2.ONE * scale_factor
                sprite.position = Vector2(100+(i%8)*200,100+row*400+floori(i/8.0)*200)
                if scale_factor == 1:
                    sprite.position.x -= 76
                else:
                    sprite.position.x += 16
                root.add_child(sprite)
    for row in [0,1]:
        var bg = ColorRect.new()
        bg.size = Vector2(1600,400)
        bg.position.y = row * 400
        bg.color = Color("261f31") if row == 0 else Color("fff0ba")
        bg.z_index = -1
        root.add_child(bg)
    await RenderingServer.frame_post_draw
    var frame = root.get_texture().get_image()
    if frame.get_size() != Vector2i(1600,800):
        quit(4)
        return
    for i in range(16):
        for row in [0,1]:
            for x in range(32):
                for y in range(32):
                    var small = frame.get_pixel(8+(i%8)*200+x,84+row*400+floori(i/8.0)*200+y)
                    for dx in range(4):
                        for dy in range(4):
                            if frame.get_pixel(52+(i%8)*200+x*4+dx,36+row*400+floori(i/8.0)*200+y*4+dy) != small:
                                push_error("Nearest scaling mismatch")
                                quit(5)
                                return
    if opaque == 0 or frame.get_pixel(8,84) == frame.get_pixel(8,484):
        quit(6)
        return
    print("Sixteen Godot atlas regions and nearest 1x/4x views passed")
    quit(frame.save_png("res://cacheglow-v0.1.0-showcase.png"))
