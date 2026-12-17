extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var texture = load("res://atlas.png")
    if not texture or texture.get_size() != Vector2(512,32):
        quit(1)
        return
    var opaque = 0
    var names = ["cairn","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]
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
    if opaque < 4000 or opaque >= 16384 or frame.get_pixel(1,1) == frame.get_pixel(1,401):
        quit(6)
        return
    print("Sixteen Godot atlas regions and nearest 1x/4x views passed")
    var checks = 0
    for a in range(16):
        for b in range(16):
            if ((a >> 1) & 1) == ((b >> 3) & 1):
                for k in range(32):
                    if atlas.get_pixel(a*32+31,k).a != atlas.get_pixel(b*32,k).a or (atlas.get_pixel(a*32+31,k).a > 0 and atlas.get_pixel(a*32+31,k) != atlas.get_pixel(b*32,k)):
                        push_error("Horizontal seam %d to %d" % [a,b])
                        quit(7)
                        return
                checks += 1
            if ((a >> 2) & 1) == (b & 1):
                for k in range(32):
                    if atlas.get_pixel(a*32+k,31).a != atlas.get_pixel(b*32+k,0).a or (atlas.get_pixel(a*32+k,31).a > 0 and atlas.get_pixel(a*32+k,31) != atlas.get_pixel(b*32+k,0)):
                        push_error("Vertical seam %d to %d" % [a,b])
                        quit(8)
                        return
                checks += 1
    if checks != 256:
        quit(9)
        return
    print("256 compatible cairn joins passed")

    var crossing = Image.create(800,192,false,atlas.get_format())
    crossing.fill(Color.TRANSPARENT)
    var paths = ["          #            # ","  #########   ######   # ","  #      #    #    ##### ","  #      ######    #     ","######   #    #    ######","     #   #    #          "]
    for y in range(6):
        for x in range(25):
            var mask = 0
            if paths[y][x] == "#":
                if y>0 and paths[y-1][x]=="#":
                    mask += 1
                if x<24 and paths[y][x+1]=="#":
                    mask += 2
                if y<5 and paths[y+1][x]=="#":
                    mask += 4
                if x>0 and paths[y][x-1]=="#":
                    mask += 8
            elif Vector2i(x,y) not in [Vector2i(0,1),Vector2i(12,0),Vector2i(16,4),Vector2i(7,3)]:
                continue
            crossing.blit_rect(atlas,Rect2i(mask*32,0,32,32),Vector2i(x*32,y*32))
    crossing.resize(1600,384,Image.INTERPOLATE_NEAREST)
    crossing.convert(Image.FORMAT_RGBA8)
    frame.convert(Image.FORMAT_RGBA8)
    frame.fill_rect(Rect2i(0,408,1600,384),Color("375a50"))
    frame.blend_rect(crossing,Rect2i(0,0,1600,384),Vector2i(0,408))
    quit(frame.save_png("res://cragroute-v0.1.0-showcase.png"))
