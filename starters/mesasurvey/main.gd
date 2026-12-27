extends "res://field.gd"

const HOME := Vector2i(0,2)
const TARGET := Vector2i(1,1)
const LOOKOUT := [Vector2i(-3,-1), Vector2i(3,-1)]
const ROCKS := [Vector2i(-2,0), Vector2i(0,-1), Vector2i(4,0), Vector2i(-4,2)]
var pointer: Node3D
var marker: Node3D
var bearings: Array[MeshInstance3D] = []
var site := HOME
var remaining := 22
var sampled := false

func ground(cell: Vector2i) -> Vector2:
    return Vector2(cell)*2.1

func _ready() -> void:
    field("a35a48","d19362","WASD or arrows   One square     /     Visit A and B, sample the crossing, return to camp")
    for x in range(-4,5):
        for y in range(-2,3):
            var spot := Vector2i(x,y)
            var sand := "d7975b" if (x+y)%2 == 0 else "e6af70"
            if spot in ROCKS:
                sand = "ac6943"
            if spot in LOOKOUT or spot == HOME:
                sand = "5f9494"
            box(xyz(ground(spot),.05),Vector3(2.035,.1,2.035),sand)
    for i in range(4):
        var center := ground(ROCKS[i])
        model(["hoodoo","arch","needle","cap"][i],center,.63,.1)
        model("agave",center+Vector2(.74,.76),.6,.1)
    for side in [-1,1]:
        for x in range(5):
            model("giant" if x%2==0 else "prickly",Vector2(side*(2+x*1.65),side*5.81),.5)
    for i in range(2):
        var start := ground(LOOKOUT[i])
        model("sight",start+Vector2(.55,-.55),.6,.1)
        tag(start,"A" if i==0 else "B",1.96)
        var ray := ground(TARGET)-start
        bearings.append(line(start,start+ray*1.45,.36,.105,"136979" if i==0 else "92304d"))
    tag(ground(HOME),"CAMP",-.87)
    marker = model("prism",ground(TARGET),.6,.1)
    pointer = model("lens",ground(HOME),.64,.1)
    reset()

func reset() -> void:
    finished = false
    sampled = false
    site = HOME
    remaining = 22
    for ray in bearings:
        ray.hide()
    refresh()

func refresh() -> void:
    pointer.position = xyz(ground(site),.1)
    marker.visible = sampled and site != TARGET
    var goal := "Read both sights"
    if bearings[0].visible and bearings[1].visible:
        goal = "Return to camp" if sampled else "Stand at the crossing"
    hud.text = "MESA SURVEY     /     %s     •     %d steps left" % [goal, remaining]
    if finished:
        hud.text = "MESA SURVEY     /     Sample delivered with %d steps left!" % remaining
    elif remaining == 0:
        hud.text = "MESA SURVEY     /     Out of steps    •    R to try another route"

func step(offset: Vector2i) -> void:
    var next := site+offset
    if finished or remaining == 0 or next in ROCKS or abs(next.x)>4 or abs(next.y)>2:
        return
    site = next
    remaining -= 1
    if site in LOOKOUT:
        bearings[LOOKOUT.find(site)].show()
    if site == TARGET and bearings[0].visible and bearings[1].visible:
        sampled = true
    finished = sampled and site == HOME
    refresh()

func press(key: int) -> void:
    match key:
        KEY_UP, KEY_W: step(Vector2i.UP)
        KEY_DOWN, KEY_S: step(Vector2i.DOWN)
        KEY_LEFT, KEY_A: step(Vector2i.LEFT)
        KEY_RIGHT, KEY_D: step(Vector2i.RIGHT)

func verify() -> void:
    press(KEY_DOWN)
    assert(remaining == 22)
    for i in range(11):
        press(KEY_UP)
        press(KEY_DOWN)
    press(KEY_LEFT)
    assert(site == HOME and remaining == 0 and not finished)
    reset()
    for c in "LLLUUURRURRRRDDLDLDL":
        press({"L":KEY_LEFT,"R":KEY_RIGHT,"U":KEY_UP,"D":KEY_DOWN}[c])
    assert(finished and sampled)
