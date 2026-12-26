extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["battery","board","bottle","bulb","carton","jar","paper","phone","tin","voucher"]:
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

const ITEMS = ["paper","tin","phone","board","jar","carton","bulb","bottle","battery","voucher"]
const BINS = [1,2,3,3,2,1,3,2,3,1]
var index
var mistakes
var remaining

func reset():
    index=0
    mistakes=0
    remaining=30.0
    queue_redraw()

func done():
    return index==10 or remaining<=0 or mistakes>=3

func _process(delta):
    if testing or done(): return
    remaining=maxf(remaining-delta,0)
    queue_redraw()

func play(key):
    if done() or key<KEY_1 or key>KEY_3: return
    if key-KEY_0==BINS[index]: index+=1
    else: mistakes+=1

func _draw():
    layout("102936","50e0c3","Recycling Line","1    2    3       Route the highlighted item       ·       Three strikes stop the line",str(index)+" / 10 sorted")
    panel(38,103,884,209,"234657")
    panel(65,129,830,10,"162637",5)
    if remaining>0: panel(65,129,830*remaining/30.0,10,"5cdec0",5)
    for i in range(5):
        var x=147+i*161
        panel(x-57,156,114,114,"f6cc7b" if i==0 else "142f40")
        if index+i<10:
            art(ITEMS[index+i],x,211,90)
    txt(87,295,"NEXT",16,"f6cc7b")
    txt(742,295,str(mistakes)+" / 3 strikes",16)
    for i in range(3):
        var x=38+i*300
        var color=["84d8b0","9ac5ff","ffb57c"][i]
        panel(x,333,284,177,"284050")
        panel(x,333,284,8,color,4)
        txt(x+23,378,str(i+1)+"    "+["Paper","Containers","Electronics"][i],22,color)
        var examples=[["paper","carton","voucher"],["jar","tin","bottle"],["phone","bulb","board","battery"]][i]
        for j in range(examples.size()): art(examples[j],x+51+61*j,439,58)
    if done(): result(index==10,"Line cleared" if index==10 else "Line stopped")

func verify():
    await capture()
    for i in range(3): press(KEY_2)
    assert(done() and index==0)
    press(KEY_R)
    for bin in [1,2,3,3,2,1,3,2,3,1]: press(KEY_0+bin)
    assert(done() and index==10 and mistakes==0)
    press(KEY_R)
    assert(not done() and remaining==30)
    finish()
