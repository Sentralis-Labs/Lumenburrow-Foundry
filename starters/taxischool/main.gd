extends "res://field.gd"

const START := Vector2(-5,5)
const GATES := [Vector2(-5,2.5), Vector2(-1,0), Vector2(3,-2.5)]
const BERTH := Vector2(6.5,-4.4)
const LIMIT := .55
var plane: Node3D
var buoys: Array[MeshInstance3D] = []
var station: MeshInstance3D
var speed := 0.0
var heading := 0.0
var at := START
var passed := 0

func _ready() -> void:
    field("146884", "24aab9", "A/D   Steer     /     W   Throttle     /     S   Brake and reverse     /     Moor at 0.55 m/s or less")
    for i in range(60):
        var ripple := Vector2((i*47%93)*.22-10, (i*67%109)*.12-6.4)
        line(ripple, ripple+Vector2(.18+i%5*.13,0), .025,.036,"48aab9")
    for x in [-8.5,-5.5,-2.5]:
        model("pier", Vector2(x,-4.75), 1, -.23)
    model("gate", Vector2(-8.5,-4.75), 1,.17)
    model("screen", Vector2(-5.5,-4.75), 1,.17)
    model("pier", Vector2(9,-4.75), .87,-.18)
    station = box(xyz(BERTH,.03),Vector3(2.2,.05,2.1),"387493",true)
    for i in range(6):
        var corner := BERTH+Vector2(-1+i*.38,-.8)
        line(corner,corner+Vector2(.28,.48),.085,.14,"e6e5be")
    tag(BERTH,"MOOR",1.42)
    for i in range(3):
        var gate: Vector2 = GATES[i]
        for side in [-1,1]:
            var post := gate+Vector2(side*1.92,0)
            box(xyz(post,.14),Vector3(.51,.28,.51),"ed5958")
            box(xyz(post,.42),Vector3(.26,.36,.26),"ffeac6")
            buoys.append(box(xyz(post,.78),Vector3(.35,.43,.35),"f8b346",true))
        tag(gate+Vector2(-1.92,0),str(i+1),1.47)
        for j in range(6):
            var tick := gate+Vector2(-1.63+.55*j,0)
            line(tick,tick+Vector2(.38,0),.059,.065,"a4e9fa")
    plane = model("mail", START, .63)
    reset()

func reset() -> void:
    finished = false
    passed = 0
    at = START
    speed = 0
    heading = 0
    draw_course()

func draw_course() -> void:
    for i in range(6):
        tint(buoys[i],"68ffd8" if i < 2*passed else ("ffbf38" if i < 2*passed+2 else "6d8199"))
    tint(station,"ffbf38" if passed == 3 else "387493")
    plane.position = xyz(at,.09)
    plane.rotation.y = PI-heading
    var info := "Cross gate %d from below" % (passed+1)
    if passed == 3:
        info = "Slow down!" if at.distance_to(BERTH) < 1.3 else "Moor at the striped berth"
    hud.text = "TAXI SCHOOL    /    %s     •     %.2f m/s" % [info, absf(speed)]
    if finished:
        hud.text = "TAXI SCHOOL    /    Moored safely    •    Course passed!"

func steer(turn: float, throttle: float, delta: float) -> void:
    if finished:
        return
    heading += turn*2.3*delta
    speed = move_toward(speed, 3.5*throttle, delta*(5 if throttle < 0 else 2.6))
    var next := (at+Vector2.UP.rotated(heading)*speed*delta).clamp(Vector2(-8.6,-5.1),Vector2(8.6,5.1))
    if (next.x < -.95 and next.y < -2.2) or (next.x > 6.85 and next.y < -2.7):
        speed = 0
        draw_course()
        return
    if passed < 3:
        var gate: Vector2 = GATES[passed]
        if at.y > gate.y and next.y <= gate.y:
            var crossing := at.lerp(next, (gate.y-at.y)/(next.y-at.y))
            if absf(crossing.x-gate.x) <= 1.2:
                passed += 1
    at = next
    finished = passed == 3 and at.distance_to(BERTH) <= .94 and absf(speed) <= LIMIT
    draw_course()

func _physics_process(delta: float) -> void:
    if not testing:
        var axes := direction()
        steer(axes.x,-axes.y,delta)

func taxi(point: Vector2) -> void:
    for i in range(180):
        var error := wrapf(Vector2.UP.angle_to(point-at)-heading, -PI, PI)
        if absf(error) < .001:
            break
        steer(clampf(error/.046,-1,1), 0, .02)
    for i in range(260):
        steer(0, .4 if at.distance_to(point) > .39 else 0.0, .02)
        if point == BERTH and at.distance_to(point) < .94 and absf(speed)>LIMIT:
            assert(not finished)
        if is_zero_approx(speed) or finished:
            break
    assert(at.distance_to(point)<1)

func verify() -> void:
    taxi(Vector2(-2,4))
    taxi(Vector2(-2,2))
    assert(passed == 0)
    reset()
    for i in range(3):
        taxi(GATES[i]+Vector2(0,.65))
        taxi(GATES[i]-Vector2(0,.65))
        assert(passed == i+1)
    taxi(BERTH)
    assert(finished and absf(speed)<=LIMIT)
