extends "res://stage.gd"

const KEYS := [KEY_A, KEY_S, KEY_D, KEY_F]
const CRESTS := ["rose","key","crown","wing"]
const NOTES := [1,3,0,2,1,1,0]
var count := 3
var cursor := 0
var playback := -1
var clock := 0.0
var glow := -1
var message := "Press SPACE to see the first phrase"
var started := false

func _ready() -> void:
    prepare("bell rose key crown wing lancet")

func play() -> void:
    started = true
    cursor = 0
    clock = 0.0
    playback = 0
    glow = NOTES[0]
    message = "Watch the bells"

func _process(delta: float) -> void:
    if glow == -1 and playback == -1:
        return
    clock += delta
    if clock >= 0.38:
        glow = -1
    if playback >= 0 and clock >= 0.64:
        clock -= 0.64
        playback += 1
        if playback == count:
            playback = -1
            message = "Your turn"
        else:
            glow = NOTES[playback]
    queue_redraw()

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    var key := (event as InputEventKey).keycode
    if key == KEY_R:
        count = 3
        result = ""
        started = false
        playback = -1
        glow = -1
        cursor = 0
        message = "SPACE to start"
    elif result.is_empty():
        if key == KEY_SPACE:
            play()
        elif started and playback == -1 and key in KEYS:
            if KEYS.find(key) != NOTES[cursor]:
                play()
                message = "Try again  /  Watch the bells"
            else:
                glow = NOTES[cursor]
                cursor += 1
                clock = 0.0
                if cursor == count:
                    if count == NOTES.size():
                        result = "The abbey rings in harmony"
                    else:
                        count += 1
                        play()
    queue_redraw()

func _draw() -> void:
    panel(0,0,960,600,"141732")
    icon("lancet",78,62,104)
    icon("lancet",882,62,104)
    caption(480,56,"ABBEY BELL CANON",35)
    caption(480,94,"PHRASE   %d / 5     ·     %d BELLS" % [count-2,count],17,"d8b6ff")
    for i in range(4):
        var x := 180 + i*200
        var lit := glow == i
        var shade := "c38b58" if lit else "48396a"
        draw_circle(Vector2(x,220),85,Color(shade))
        panel(x-85,220,170,192,shade)
        panel(x-80,220,160,188,"765250" if lit else "272345")
        if lit:
            draw_circle(Vector2(x,272),61,Color("ffe8b6"))
        icon(CRESTS[i],x,174,64)
        var y := 272 if lit else 290
        var span: Vector2 = [Vector2(96,96),Vector2(96,132),Vector2(150,104),Vector2(148,144)][i]
        draw_texture_rect(art.bell,Rect2(Vector2(x,y)-span/2,span),false)
        var bronze := Color("904728")
        match i:
            0:
                draw_circle(Vector2(x,y),7,bronze)
            1:
                panel(x-3,y-12,6,24,"904728")
                panel(x-7,y+6,7,5,"904728")
                draw_circle(Vector2(x,y-12),7,bronze,false,3)
            2:
                for j in [-1,0,1]:
                    panel(x+j*12-3,y-8+abs(j)*6,6,17-abs(j)*6,"904728")
            3:
                for j in range(3):
                    panel(x-17+4*j,y-11+7*j,34-j*8,4,"904728")
        caption(x,391,["A","S","D","F"][i],26)
    for i in range(count):
        var filled := i <= playback if playback >= 0 else i < cursor
        draw_circle(Vector2(480+(i-(count-1)*0.5)*31,447),7,Color("ffe893" if filled else "544772"))
    caption(480,501,message,24,"f5d499")
    footer("A   S   D   F    Echo the bells      /      SPACE  Replay")

func verify() -> void:
    set_process(false)
    press(KEY_SPACE)
    press(KEY_A)
    assert(playback == 0 and cursor == 0)
    await capture()
    for i in range(3):
        _process(0.64)
    press(KEY_A)
    assert(playback == 0 and cursor == 0)
    for length in range(3,8):
        for i in range(length):
            _process(0.64)
        assert(playback == -1)
        for i in range(length):
            press(KEYS[NOTES[i]])
    assert(result != "")
    press(KEY_R)
    assert(not started and result == "" and count == 3)
    finish()
