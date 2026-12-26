extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["basket","buds","crocus","bulb","threads","vials"]:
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

var picked
var cursor
var turn
var damage
const RIPEN = [0,2,5,8, 1,3,6,9, 3,4,7,10]

func reset():
    picked=[]
    cursor=Vector2i.ZERO
    turn=0
    damage=0
    queue_redraw()

func done():
    return turn>=18 or picked.size()==8 or damage==2

func play(key):
    if done(): return
    var steps={KEY_UP:Vector2i.UP, KEY_DOWN:Vector2i.DOWN, KEY_LEFT:Vector2i.LEFT, KEY_RIGHT:Vector2i.RIGHT}
    if steps.has(key):
        var next=cursor+steps[key]
        if not Rect2i(0,0,4,3).has_point(next): return
        cursor=next
    elif key==KEY_SPACE:
        var index=cursor.x+4*cursor.y
        if index in picked: return
        if turn>=RIPEN[index]:
            picked.append(index)
        else:
            damage+=1
    else: return
    turn+=1

func _draw():
    layout("38233b","ffcf72","Crocus Harvest","Arrows    Select a bed          Space    Pick an open crocus",str(18-turn)+" turns left")
    panel(38,104,589,405,"603952")
    for i in range(12):
        var x=121+141*(i%4)
        var y=181+125*int(i/4.0)
        var selected=i==cursor.x+4*cursor.y
        if selected: panel(x-68,y-60,136,120,"ffcf72")
        panel(x-62,y-54,124,108,"342038")
        var icon="bulb" if i in picked else ("buds" if turn<RIPEN[i] else "crocus")
        art(icon,x,y,89)
    panel(651,104,271,405,"59344f")
    art("basket",786,186,110)
    txt(693,281,str(picked.size())+" / 8 blooms",25)
    txt(693,330,"Damaged   "+str(damage)+" / 2",19,"ffb998")
    txt(693,398,"Buds open as",18)
    txt(693,425,"turns pass.",18)
    if done(): result(picked.size()==8,"Harvest complete" if picked.size()==8 else "Harvest missed")

func verify():
    await capture()
    press(KEY_RIGHT)
    press(KEY_SPACE)
    assert(damage==1 and picked.is_empty())
    press(KEY_R)
    for step in [KEY_SPACE,KEY_DOWN,KEY_SPACE,KEY_DOWN,KEY_SPACE,KEY_RIGHT,KEY_SPACE,KEY_UP,KEY_SPACE,KEY_UP,KEY_SPACE,KEY_RIGHT,KEY_SPACE,KEY_DOWN,KEY_SPACE]:
        press(step)
    assert(done() and picked.size()==8 and damage==0)
    press(KEY_R)
    assert(turn==0 and not done())
    finish()
