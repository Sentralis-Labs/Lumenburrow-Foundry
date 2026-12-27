extends "res://stage.gd"

const DEVICES := ["phone","returner","camera","robot","intercom","kiosk"]
const KEYS := [KEY_A,KEY_S,KEY_D]
const STATES := ["Working","Faulty","Broken"]
const PALETTE := ["72efd0","ffce71","ffa0a4"]
const ROUTE := [2,0,1,0,2,1,1,0,2,1,2,0,0,1,2]
const INTERVAL := 4.0
var active := false
var elapsed := 0.0
var front := 0
var arrived := 3
var feedback := "Sort the leftmost device"

func _ready() -> void:
    prepare("phone returner intercom camera kiosk robot board cord voucher")

func feed() -> void:
    arrived = mini(arrived+1,ROUTE.size())
    if arrived-front >= 6:
        result = "Conveyor jammed"
        active = false

func _process(delta: float) -> void:
    if active and arrived < ROUTE.size():
        elapsed += delta
        if elapsed >= INTERVAL:
            elapsed -= INTERVAL
            feed()
        queue_redraw()

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    var key := (event as InputEventKey).keycode
    if key == KEY_R:
        active = false
        elapsed = 0.0
        front = 0
        arrived = 3
        result = ""
        feedback = "Sort the leftmost device"
    elif result.is_empty():
        if key == KEY_SPACE:
            active = not active
        elif active and key in KEYS:
            if KEYS.find(key) != ROUTE[front]:
                feedback = "Wrong chute  /  Try this device again"
                feed()
            else:
                front += 1
                feedback = "Routed  /  Next device"
                if front == ROUTE.size():
                    result = "All devices recovered"
                    active = false
                elif front == arrived:
                    feed()
    queue_redraw()

func _draw() -> void:
    panel(0,0,960,600,"151d2b")
    panel(0,0,960,111,"202e40")
    caption(250,54,"RECYCLING LINE",33)
    caption(250,88,"SHIFT   01      /      DEVICE RECOVERY",15,"b4cee3")
    caption(745,64,"%02d / 15    SORTED" % front,24,"9df0df")
    caption(480,151,feedback if active else "Press SPACE to run the conveyor",21)
    panel(36,314,888,25,"0a1019")
    for n in range(32):
        draw_circle(Vector2(51+27.5*n,326),8,Color("3a5266"))
    for i in range(6):
        var x := 115 + i*146
        panel(x-68,177,136,133,"455569" if i == 0 else "202e40")
        if i + front < arrived:
            var state: int = ROUTE[i+front]
            icon(DEVICES[(i+front)%6],x,230,92)
            caption(x,296,STATES[state],18,PALETTE[state])
        else:
            caption(x,253,"+",22,"6c8099")
    if arrived < ROUTE.size():
        panel(36,350,888,6,"314255")
        panel(36,350,888*(1.0-elapsed/INTERVAL),6,"f6b75f")
    for i in range(3):
        var x := 189 + i*291
        panel(x-136,389,272,109,"273447")
        panel(x-136,389,272,5,PALETTE[i])
        icon(["voucher","cord","board"][i],x-88,444,66)
        caption(x+27,439,["A   REUSE","S   REPAIR","D   PARTS"][i],20)
        caption(x+27,471,STATES[i],17,PALETTE[i])
    footer("A   S   D    Route first device     /     SPACE  Start or pause")

func verify() -> void:
    set_process(false)
    press(KEY_D)
    assert(front == 0)
    press(KEY_SPACE)
    _process(4.0)
    await capture()
    press(KEY_SPACE)
    _process(4.0)
    assert(arrived == 4)
    press(KEY_SPACE)
    press(KEY_A)
    assert(arrived == 5 and front == 0)
    _process(4.0)
    assert(result == "Conveyor jammed")
    press(KEY_R)
    press(KEY_SPACE)
    for index in ROUTE:
        press(KEYS[index])
    assert(result == "All devices recovered" and front == 15)
    press(KEY_R)
    assert(result == "" and front == 0 and arrived == 3 and not active)
    finish()
