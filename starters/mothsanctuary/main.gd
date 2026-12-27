extends "res://field.gd"

const ROUTE := [Vector2(-8.7,2), Vector2(-6,2), Vector2(-1,-3), Vector2(-1,3), Vector2(5,3), Vector2(8,0)]
const INITIAL := [0,4,7,5]
var angles: Array = []
var selected := 0
var beams: Array[MeshInstance3D] = []
var arrows: Array[Node3D] = []
var moths: Array[Node3D] = []
var halo: MeshInstance3D
var aligned := 0
var flight := 0.0

func _ready() -> void:
    field("251e41","49376f","Left / Right   Select     /     Space   Turn 45° clockwise     /     Connect 1 → 2 → 3 → 4 → Pool")
    for x in range(-9,10,2):
        for y in range(-5,6,2):
            box(Vector3(x,.015,y),Vector3(1.94,.03,1.94),"322d54" if (x+y)%4 == 0 else "39345d")
    for side in [-1,1]:
        model("shrine",Vector2(8*side,-4.1),1.0)
        for x in [3.5,5.5,9.5]:
            model("lamp",Vector2(side*x,-4.25),.76)
            model("perch",Vector2(side*x,5.4),.67)
    model("entry",ROUTE[0],.61).rotation.y = PI*.27
    model("pool",ROUTE.back(),1.1)
    tag(ROUTE.back(),"POOL",1.45)
    line(ROUTE[0],ROUTE[1],.59,.12,"ffca56")
    for i in range(4):
        var at: Vector2 = ROUTE[i+1]
        model("altar",at,.61)
        tag(at,str(i+1),2.5)
        var arrow := Node3D.new()
        add_child(arrow)
        arrow.position = xyz(at,1.31)
        line(at,at+Vector2(1.7,0),1.31,.14,"fff1a2").reparent(arrow)
        for side in [-1,1]:
            line(at+Vector2(1.7,0),at+Vector2(1.17,side*.43),1.31,.15,"fff1a2").reparent(arrow)
        arrows.append(arrow)
        beams.append(line(at,ROUTE[i+2],.59,.12,"70fce6"))
    halo = box(Vector3.ZERO,Vector3(1.66,.085,1.66),"fa679d",true)
    for name_id in ["luna","ember","frost"]:
        moths.append(model(name_id,ROUTE.front(),1.26))
    reset()

func reset() -> void:
    angles = INITIAL.duplicate()
    selected = 0
    finished = false
    flight = 0
    illuminate()
    place_moths()

func illuminate() -> void:
    aligned = 0
    halo.position = xyz(ROUTE[selected+1],.11)
    for i in range(4):
        var theta: float = angles[i]*PI/4
        arrows[i].rotation.y = -theta
        var at: Vector2 = ROUTE[i+1]
        if aligned == i and at.direction_to(ROUTE[i+2]).dot(Vector2.RIGHT.rotated(theta)) > .999:
            aligned += 1
        beams[i].visible = aligned > i
    hud.text = "MOTH SANCTUARY     /     Collector %d     •     %d of 4 linked" % [selected+1,aligned]
    if aligned == 4:
        halo.hide()
        hud.text = "MOTH SANCTUARY     /     Follow the light…"
    else:
        halo.show()

func press(key: int) -> void:
    if aligned == 4:
        return
    match key:
        KEY_LEFT: selected = (selected+3)%4
        KEY_RIGHT: selected = (selected+1)%4
        KEY_SPACE: angles[selected] = (angles[selected]+1)%8
    illuminate()

func place_moths() -> void:
    for i in range(3):
        var phase := clampf(flight-i*.32,0,5)
        var section := mini(int(phase),4)
        var start: Vector2 = ROUTE[section]
        var position_2d := start.lerp(ROUTE[section+1],phase-section)
        if phase == 0 or phase == 5:
            position_2d += Vector2((i-1)*.9, abs(i-1)*.7)
        moths[i].position = xyz(position_2d,1.8+.27*sin(flight*8+i))
        moths[i].rotation.z = .14*sin(flight*13+i)

func advance(delta: float) -> void:
    if aligned != 4 or finished:
        return
    flight += delta
    place_moths()
    if flight >= 5.64:
        finished = true
        hud.text = "MOTH SANCTUARY     /     All three moths are home!"

func _physics_process(delta: float) -> void:
    if not testing:
        advance(delta)

func verify() -> void:
    press(KEY_LEFT)
    assert(selected == 3)
    advance(1)
    assert(flight == 0)
    reset()
    for count in [7,6,1,2]:
        for i in range(count):
            press(KEY_SPACE)
        press(KEY_RIGHT)
    assert(aligned == 4 and not finished)
    for i in range(360):
        advance(1.0/60)
    assert(finished and moths[1].position.distance_to(xyz(ROUTE.back(),1.8)) < .5)
