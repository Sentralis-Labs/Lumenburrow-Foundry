extends "res://stage.gd"

const INITIAL := [2,1,0,1,2,0]
const GOAL := 9
const SEASON := 12
var plots := INITIAL.duplicate()
var flowers := 0
var day := 1
var note := "Only pick the open blooms"

func _ready() -> void:
    prepare("basket buds crocus bulb rows")

func turn(plot: int) -> void:
    if plot == -1:
        note = "A quiet day in the fields"
    elif plots[plot] == 2:
        flowers += 1
        note = "One bloom gathered"
    else:
        flowers = maxi(0, flowers - 1)
        note = "Not ripe  /  Crop disturbed"
    for i in range(plots.size()):
        plots[i] = 0 if i == plot else (plots[i]+1)%4
    if flowers >= GOAL:
        result = "Harvest gathered"
    elif day == SEASON:
        result = "Winter has arrived"
    else:
        day += 1

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    var key := (event as InputEventKey).keycode
    if key == KEY_R:
        day = 1
        flowers = 0
        result = ""
        plots = INITIAL.duplicate()
        note = "Only pick the open blooms"
    elif result.is_empty():
        if key == KEY_SPACE:
            turn(-1)
        elif key >= KEY_1 and key <= KEY_6:
            turn(key-KEY_1)
    queue_redraw()

func _draw() -> void:
    panel(0,0,960,600,"122f32")
    caption(480,55,"CROCUS HARVEST",34)
    caption(480,95,note,21,"ffd398")
    caption(122,70,"DAY   %02d / 12" % day,19)
    icon("basket",768,64,66)
    caption(853,70,"%d / 9" % flowers,24)
    for i in range(6):
        var x := 208 + i%3*272
        var y := 215 + floori(i/3.0)*194
        var stage: int = plots[i]
        var ripe := stage == 2
        panel(x-122,y-84,244,174,"e8ae71" if ripe else "3c6760")
        panel(x-119,y-81,238,168,"4e344a" if ripe else "203e3f")
        panel(x-105,y-66,35,35,"16262e")
        caption(x-88,y-41,str(i+1),20)
        icon(["bulb","buds","crocus","rows"][stage],x,y-15,120)
        caption(x,y+67,["Bulb","Bud","BLOOM","Dormant"][stage],19,"ffce90" if ripe else "bcdad1")
    footer("1 – 6   Pick one plot      /      SPACE  Rest a day")

func verify() -> void:
    await capture()
    press(KEY_1)
    assert(flowers == 1)
    press(KEY_1)
    assert(flowers == 0)
    for i in range(10):
        press(KEY_SPACE)
    assert(result == "Winter has arrived")
    press(KEY_R)
    for i in range(3):
        press(KEY_1)
        press(KEY_2)
        press(KEY_3)
    assert(result == "Harvest gathered" and day == 9)
    press(KEY_R)
    assert(plots == INITIAL and flowers == 0 and result == "")
    finish()
