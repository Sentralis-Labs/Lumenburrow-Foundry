extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["chime","glyph","candle","prism","orb","eclipse"]:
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

const NOTES = [1,3,0,2,2,1,0]
const ICONS = ["glyph","prism","orb","eclipse"]
const COLORS = ["f8ba75","92dbce","ea97ad","a097ef"]
var count
var timer
var pos
var failed
var flash

func reset():
    count=3
    pos=0
    timer=0.0
    failed=false
    flash=-1
    queue_redraw()

func showing():
    return timer<count*0.84

func _process(dt):
    if testing or count>7 or failed: return
    timer+=dt
    queue_redraw()

func play(key):
    if count>7 or failed or showing() or key<KEY_1 or key>KEY_4: return
    flash=key-KEY_1
    failed=flash!=NOTES[pos]
    if failed: return
    pos+=1
    if pos==count:
        pos=0
        count+=1
        flash=-1
        timer=-0.45

func _draw():
    layout("231e37","f9cd80","Abbey Bell Canon","1    2    3    4      Repeat the order after the bells finish", "Round   "+str(min(count-2,5))+" / 5")
    panel(38,110,884,398,"353051")
    var lit=flash
    if showing():
        lit=NOTES[int(timer/0.84)] if timer>=0 and fmod(timer,0.84)<0.56 else -1
    txt(74,160,"Watch the bells" if showing() else "Your turn",24)
    for i in range(count):
        draw_circle(Vector2(624+i*34,152),7,Color("f9cd80" if pos>i else "67628a"))
    for i in range(4):
        var x=155+i*216
        panel(x-91,201,182,264,COLORS[i] if lit==i else "221c39",80)
        draw_circle(Vector2(x,318),67,Color("464064"))
        art("chime",x,291,96)
        art(ICONS[i],x,358,54)
        txt(x-10,433,str(i+1),28,"241e35" if lit==i else COLORS[i])
    if failed or count>7:
        result(not failed,"The canon is complete" if not failed else "A different bell rang")

func verify():
    await capture()
    press(KEY_1)
    assert(not failed)
    timer=10
    press(KEY_1)
    assert(failed)
    press(KEY_R)
    for n in range(3,8):
        timer=10
        for i in range(n): press(KEY_1+NOTES[i])
    assert(count==8 and not failed)
    press(KEY_R)
    assert(count==3 and showing())
    finish()
