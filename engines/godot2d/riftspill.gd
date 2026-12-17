extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var texture = load("res://atlas.png")
    if not texture or texture.get_size() != Vector2(512,32):
        quit(1)
        return
    var opaque = 0
    var names = ["pool","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]
    var atlas = texture.get_image()
    for i in range(16):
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
    if opaque != 16384 or frame.get_pixel(1,1) == frame.get_pixel(1,401):
        quit(6)
        return
    print("Sixteen Godot atlas regions and nearest 1x/4x views passed")
    var checks = 0
    for a in range(16):
        for b in range(16):
            if ((a >> 1) & 1) == ((b >> 3) & 1):
                for k in range(32):
                    if atlas.get_pixel(a*32+31,k) != atlas.get_pixel(b*32,k):
                        push_error("Horizontal seam %d to %d" % [a,b])
                        quit(7)
                        return
                checks += 1
            if ((a >> 2) & 1) == (b & 1):
                for k in range(32):
                    if atlas.get_pixel(a*32+k,31) != atlas.get_pixel(b*32+k,0):
                        push_error("Vertical seam %d to %d" % [a,b])
                        quit(8)
                        return
                checks += 1
    if checks != 256:
        quit(9)
        return
    print("256 compatible pool joins passed")

    var crossing = Image.create(800,192,false,atlas.get_format())
    var links = {}
    for path in [
        [Vector2i(0,3),Vector2i(4,3),Vector2i(4,1),Vector2i(8,1),Vector2i(8,4),Vector2i(12,4),Vector2i(12,2),Vector2i(16,2),Vector2i(16,3),Vector2i(21,3),Vector2i(21,1),Vector2i(24,1)],
        [Vector2i(2,0),Vector2i(2,5)],
        [Vector2i(6,1),Vector2i(6,4),Vector2i(8,4)],
        [Vector2i(10,4),Vector2i(10,2),Vector2i(13,2)],
        [Vector2i(14,5),Vector2i(14,2),Vector2i(15,2),Vector2i(15,0)],
        [Vector2i(18,0),Vector2i(18,3),Vector2i(19,3),Vector2i(19,5)],
        [Vector2i(23,1),Vector2i(23,4),Vector2i(21,4)]]:
        var p = path[0]
        for target in path:
            var delta = (target-p).sign()
            while p != target:
                var direction = [Vector2i.UP,Vector2i.RIGHT,Vector2i.DOWN,Vector2i.LEFT].find(delta)
                links[p] = links.get(p,0) | (1<<direction)
                p += delta
                links[p] = links.get(p,0) | (1<<((direction+2)%4))
    crossing.fill(Color("#30263f"))
    for y in range(6):
        for x in range(25):
            var pos = Vector2i(x,y)
            var mask = links.get(pos,0)
            if mask == 0 and not pos in [Vector2i(0,1),Vector2i(4,5),Vector2i(11,0),Vector2i(16,5),Vector2i(20,0)]:
                continue
            crossing.blit_rect(atlas,Rect2i(mask*32,0,32,32),Vector2i(x*32,y*32))
    crossing.resize(1600,384,Image.INTERPOLATE_NEAREST)
    crossing.convert(frame.get_format())
    frame.blit_rect(crossing,Rect2i(0,0,1600,384),Vector2i(0,408))
    quit(frame.save_png("res://riftspill-v0.1.0-showcase.png"))
