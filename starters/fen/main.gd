extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["treefrog","lily","firefly","willow","reeds","ripple"]:
        images[item] = load("res://art/" + item + ".png")
    testing = "--verify" in OS.get_cmdline_user_args()
    reset()
    if testing:
        verify.call_deferred()

func _unhandled_key_input(event):
    if event.pressed and not event.echo:
        press(event.keycode)

func press(key):
    if key == KEY_R:
        reset()
    else:
        play(key)
    queue_redraw()

func panel(x,y,w,h,c,r=12):
    var style = StyleBoxFlat.new()
    style.bg_color = Color(c)
    style.set_corner_radius_all(r)
    draw_style_box(style, Rect2(x,y,w,h))

func txt(x,y,value,size=19,c="fff6db"):
    draw_string(ThemeDB.fallback_font, Vector2(x,y),str(value),HORIZONTAL_ALIGNMENT_LEFT,-1,size,Color(c))

func art(id,x,y,size=48):
    draw_texture_rect(images[id],Rect2(x-size/2.0,y-size/2.0,size,size),false)

func layout(tone,accent,title,guide,score):
    draw_rect(Rect2(0,0,960,600),Color(tone))
    panel(38,38,9,44,accent,4)
    txt(61,71,title,34)
    txt(708,67,score,21,accent)
    txt(38,562,guide,18)
    txt(812,562,"R   Restart",18,accent)

func result(win,caption):
    panel(195,210,570,173,"10142b")
    txt(243,277,caption,32,"86f3c3" if win else "ffad94")
    txt(244,333,"Press R to try again",21)

func capture():
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png")==OK)

func finish():
    print("STARTER PLAYTHROUGH OK")
    get_tree().quit()

const STEP = {KEY_LEFT:Vector2i.LEFT, KEY_RIGHT:Vector2i.RIGHT, KEY_UP:Vector2i.UP, KEY_DOWN:Vector2i.DOWN, KEY_SPACE:Vector2i.ZERO}
var frog
var tide
var lights
var fell

func reset():
    frog=Vector2i(0,2)
    tide=0
    lights=[Vector2i(2,2),Vector2i(4,1),Vector2i(6,2)]
    fell=false
    queue_redraw()

func stable(at,t):
    if at.x in [0,8]: return true
    return (at.x+at.y+t)%4!=0

func play(key):
    if fell or frog.x==8 or not STEP.has(key): return
    var to=frog+STEP[key]
    if not Rect2i(0,0,9,5).has_point(to): return
    if to.x==8 and lights: return
    tide+=1
    frog=to
    fell=not stable(frog,tide)
    if not fell: lights.erase(frog)

func _draw():
    layout("102730","f3dc81","Lantern Fen Crossing","Arrows    Hop       Space    Wait       ·       Gold dots mark safe landings",str(3-lights.size())+" / 3 lights")
    panel(39,103,882,419,"173d49",18)
    for x in range(9):
        for y in range(5):
            var cell=Vector2i(x,y)
            var u=104+x*94
            var v=153+y*80
            if x in [0,8]:
                panel(u-42,v-40,84,79,"356550",6)
                art("willow" if y==0 else "reeds",u,v,64)
            else:
                art("lily" if stable(cell,tide) else "ripple",u,v,72)
                if stable(cell,tide+1):
                    draw_circle(Vector2(u,v+26),4,Color("f7db82"))
            if cell in lights:
                draw_circle(Vector2(u,v-13),23,Color("492e45"))
                art("firefly",u,v-15,54)
            if cell==frog:
                draw_circle(Vector2(u,v),32,Color("ffda83"))
                art("treefrog",u,v,59)
    if fell or frog.x==8: result(not fell,"Lost in the water" if fell else "All lights delivered!")

func verify():
    await capture()
    press(KEY_RIGHT)
    assert(fell)
    press(KEY_R)
    press(KEY_SPACE)
    for key in [KEY_RIGHT,KEY_RIGHT,KEY_UP,KEY_RIGHT,KEY_RIGHT,KEY_DOWN,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT]:
        press(key)
    assert(not fell and lights.is_empty() and frog.x==8)
    press(KEY_R)
    assert(tide==0 and lights.size()==3)
    finish()
