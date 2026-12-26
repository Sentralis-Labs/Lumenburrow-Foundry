extends Node2D
var images = {}
var testing = false

func _ready():
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["sight","bull","wind","hit","miss","bonus","points","victory"]:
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

const WIND = [35,-50,70,-25,45,-65]
var shots
var score
var aim
var elapsed
var last

func reset():
    shots = 0
    score = 0
    aim = 480.0
    elapsed = 0.0
    last = ""
    queue_redraw()

func target():
    return 480.0 + 220.0*sin(elapsed*1.55)

func _process(delta):
    if testing or shots>=6: return
    elapsed += delta
    aim = clampf(aim + Input.get_axis("ui_left","ui_right")*delta*270,100,860)
    queue_redraw()

func play(key):
    if key != KEY_SPACE or shots>=6: return
    var diff = abs(aim + WIND[shots] - target())
    var points = 10 if diff<14 else (7 if diff<32 else (4 if diff<56 else 0))
    score += points
    last = "+"+str(points) if points else "Miss"
    shots += 1

func _draw():
    layout("162d38","ffc66a","Tournament Wind Trials","←   →     Aim            SPACE     Shoot with the wind",str(score)+" / 60 pts")
    panel(38,108,884,400,"26535a",20)
    for i in range(15):
        var x = 60+i*60
        draw_line(Vector2(x,194),Vector2(x,391),Color("366a68"),1)
        draw_line(Vector2(x,390),Vector2(x,401),Color("87c3b5"),2)
    var c = Vector2(target(),289)
    for i in range(5):
        draw_circle(c,82-i*17,Color(["f7eacc","213345","5bb6ce","df554b","ffcf60"][i]))
    draw_arc(c,88,0,TAU,90,Color("f7eacc"),2)
    draw_dashed_line(Vector2(aim,409),Vector2(aim,182),Color("ffffff"),2,7)
    art("sight",aim,291,64)
    var wind = WIND[min(shots,5)]
    art("wind",84,147)
    txt(119,155,"Wind    "+("%+d" % wind)+" px",22)
    txt(717,155,"Shot    "+str(min(shots+1,6))+" / 6",22)
    art("points",87,458)
    txt(121,465,"Goal    36 points",21)
    txt(773,466,last,22,"ffc66a")
    for i in range(6):
        art("hit" if i<shots else "bull",361+i*49,455,38)
    if shots==6:
        result(score>=36,"Victory!    "+str(score)+" points" if score>=36 else "Keep practicing")

func verify():
    elapsed = 0.56
    queue_redraw()
    await get_tree().process_frame
    await capture()
    aim = 125
    press(KEY_SPACE)
    assert(score==0 and shots==1)
    press(KEY_R)
    for j in range(6):
        aim = target()-WIND[j]
        press(KEY_SPACE)
    press(KEY_SPACE)
    assert(score==60 and shots==6)
    press(KEY_R)
    assert(score==0 and shots==0)
    finish()
