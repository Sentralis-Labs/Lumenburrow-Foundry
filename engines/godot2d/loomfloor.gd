extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var texture = load("res://atlas.png")
    if not texture or texture.get_size() != Vector2(512,32):
        quit(1)
        return
    var opaque = 0
    var names = ["upperleft","north","upperright","west","medallion","east","lowerleft","south","lowerright","weave","planks","joinery","threshold","grating","cellar","shavings"]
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
    var joins = 0
    for a in range(16):
        for b in range(16):
            var ax = a%3 if a<9 else 1
            var bx = b%3 if b<9 else 1
            var ay = floori(a/3.0) if a<9 else 1
            var by = floori(b/3.0) if b<9 else 1
            if (ay+1 if a<10 and ax<2 else 0)==(by+1 if b<10 and bx>0 else 0):
                for k in range(32):
                    if atlas.get_pixel(a*32+31,k) != atlas.get_pixel(b*32,k):
                        push_error("Horizontal join %d to %d" % [a,b])
                        quit(7)
                        return
                joins += 1
            if (ax+1 if a<10 and ay<2 else 0)==(bx+1 if b<10 and by>0 else 0):
                for k in range(32):
                    if atlas.get_pixel(a*32+k,31) != atlas.get_pixel(b*32+k,0):
                        push_error("Vertical join %d to %d" % [a,b])
                        quit(8)
                        return
                joins += 1
    if joins != 196:
        quit(9)
        return
    print("All 196 compatible floor joins passed")
    var floors = Image.create(800,192,false,atlas.get_format())
    floors.fill(Color("352439"))
    for y in range(6):
        for x in range(25):
            var tile = 10
            if y in [1,2,3] and x%6 in [1,2,3]:
                tile = (y-1)*3+x%6-1
                if tile==4 and x==8:
                    tile=9
            elif x%6==5:
                tile=11
            elif y==5 and x%6==2:
                tile=12
            elif x%6==4 and y==4:
                tile=13+floori(x/6.0)%3
            floors.blit_rect(atlas,Rect2i(tile*32,0,32,32),Vector2i(x*32,y*32))
    floors.resize(1600,384,Image.INTERPOLATE_NEAREST)
    floors.convert(frame.get_format())
    frame.blit_rect(floors,Rect2i(0,0,1600,384),Vector2i(0,408))
    quit(frame.save_png("res://loomfloor-v0.1.0-showcase.png"))
