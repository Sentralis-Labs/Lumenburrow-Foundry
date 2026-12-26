extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["twirl","frost","glide","spin","trail","finale"]:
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

const DIRS = {KEY_UP:Vector2i.UP,KEY_DOWN:Vector2i.DOWN,KEY_LEFT:Vector2i.LEFT,KEY_RIGHT:Vector2i.RIGHT}
const ROCKS = [Vector2i(6,0),Vector2i(5,5),Vector2i(1,4),Vector2i(4,3),Vector2i(7,2),Vector2i(3,3)]
const FLAGS = [Vector2i(0,2),Vector2i(1,0),Vector2i(5,3),Vector2i(4,4),Vector2i(8,4)]
var skater
var flags
var moves
var track

func reset():
    skater=Vector2i(0,5)
    flags=FLAGS.duplicate()
    moves=0
    track=[]
    queue_redraw()

func play(key):
    if moves>=8 or not DIRS.has(key) or flags.is_empty(): return
    var path=[]
    while true:
        var next=skater+DIRS[key]
        if next in ROCKS or not Rect2i(0,0,9,6).has_point(next): break
        path.append(skater)
        skater=next
        flags.erase(skater)
    if path:
        moves+=1
        track=path

func _draw():
    layout("1b1f45","6becdf","Rink Ribbon Puzzle","Arrow keys     Slide until blocked       ·       Collect the ribbons",str(8-moves)+" moves left")
    panel(39,105,604,410,"6176bb",14)
    for row in range(6):
        for col in range(9):
            var at=Vector2i(col,row)
            var x=81+col*65
            var y=147+row*65
            panel(x-31,y-31,62,62,"80c5dc" if (row+col)%2 else "b3e9f2",6)
            if at in ROCKS:
                panel(x-31,y-31,62,62,"344382",6)
                art("frost",x,y,52)
            if at in track: art("trail",x,y,38)
            if at in flags: art("twirl",x,y,57)
            if at==skater:
                draw_circle(Vector2(x,y),27,Color("1a233b"))
                art("glide",x,y,55)
    panel(668,105,250,410,"303562")
    art("finale",793,182,96)
    txt(706,276,"RIBBONS",22,"6becdf")
    txt(705,329,str(5-flags.size())+" / 5",40)
    txt(705,406,"Snowflakes",19)
    txt(705,435,"stop a slide.",19)
    if flags.is_empty() or moves==8:
        result(flags.is_empty(),"All ribbons collected!" if flags.is_empty() else "Out of moves")

func verify():
    await capture()
    press(KEY_LEFT)
    assert(moves==0)
    for i in range(4):
        press(KEY_UP)
        press(KEY_DOWN)
    assert(moves==8 and not flags.is_empty())
    press(KEY_R)
    for key in [KEY_UP,KEY_RIGHT,KEY_DOWN,KEY_LEFT,KEY_UP,KEY_RIGHT,KEY_DOWN,KEY_RIGHT]:
        press(key)
    assert(flags.is_empty())
    press(KEY_R)
    assert(flags.size()==5 and moves==0)
    finish()
