extends "res://field.gd"

const START := Vector2(-8, 5.6)
const PICKUPS := [Vector2(-8, -3), Vector2(0, 4.5), Vector2(8, -3)]
const LOCKERS := [Vector2(0, -3), Vector2(8, 4.5), Vector2(-8, 4.5)]
var runner: Node3D
var loads: Array[Node3D] = []
var pads: Array[MeshInstance3D] = []
var islands: Array[Rect2] = []
var location := START
var delivered := 0
var carrying := false
var stride := 0.0

func _ready() -> void:
    field("293451", "7b54bd", "WASD or arrows   Run      /      Pick up gold parcels and deliver to the matching pad")
    for lane in [-8, 0, 8]:
        box(Vector3(lane, .008, 0), Vector3(2.75, .016, 13.3), "405071")
        for side in [-1, 1]:
            line(Vector2(lane+side*1.22, -6.55), Vector2(lane+side*1.22, 6.55), .03, .055, "699ebf")
    for x in [-4, 4]:
        var center := Vector2(x, 0)
        islands.append(Rect2(center-Vector2(2.85, 2.85), Vector2(5.7, 5.7)))
        box(xyz(center, .14), Vector3(4.9, .28, 4.9), "8264ba")
        model("window", center, 1.55, .28)
        model("canopy", center, 1.55, .28)
        model("folding", center+Vector2(-1.5, 1.7), .9, .28)
        model("returns", center+Vector2(1.45, 1.72), .85, .28)
        for z in [-4, 4]:
            for i in range(7):
                box(Vector3(x-3+i, .018, z), Vector3(.23, .035, 1.3), "98b3ce")
    for i in range(3):
        var stop: Vector2 = LOCKERS[i]
        var cabinet := stop+Vector2(1.77 if i == 1 else -1.77, -.15)
        model("parcel", cabinet, 1.12)
        tag(cabinet, str(i+1), 2.45)
        pads.append(box(xyz(stop,.05), Vector3(1.62,.08,1.62), "467696", true))
        var parcel := box(xyz(PICKUPS[i], .5), Vector3(.86,.86,.86), "ffb53e", true)
        for strip in [Vector3(.15,.9,.9), Vector3(.9,.9,.15)]:
            box(parcel.position, strip, "e35241", true).reparent(parcel)
        loads.append(parcel)
    runner = model("runner", START, 1.05)
    reset()

func reset() -> void:
    finished = false
    location = START
    stride = 0
    runner.rotation.y = PI
    delivered = 0
    carrying = false
    update_route()

func update_route() -> void:
    runner.position = xyz(location, .095+absf(sin(stride))*.11)
    for i in range(3):
        tint(pads[i], "6afacd" if i < delivered else ("ffd264" if i == delivered and carrying else "456890"))
        loads[i].visible = i == delivered
        loads[i].position = xyz(location, 2.3) if carrying else xyz(PICKUPS[i], .53)
    hud.text = "COURIER   /   Route %d of 3     •     %s" % [delivered+1, "Deliver to pad "+str(delivered+1) if carrying else "Find the gold parcel"]
    if finished:
        hud.text = "COURIER    /    All three deliveries signed for!"

func walk(move: Vector2, delta: float) -> void:
    if finished or move == Vector2.ZERO:
        return
    var offset := move * minf(.16, 5.6*delta)
    for axis: Vector2 in [Vector2(offset.x,0), Vector2(0,offset.y)]:
        var next := (location+axis).clamp(Vector2(-9.7,-5.6),Vector2(9.7,5.9))
        if not islands[0].has_point(next) and not islands[1].has_point(next):
            location = next
    runner.rotation.y = atan2(move.x, move.y)
    stride += delta*12
    if not carrying and location.distance_to(PICKUPS[delivered]) < .85:
        carrying = true
    elif carrying and location.distance_to(LOCKERS[delivered]) < .85:
        delivered += 1
        finished = delivered == 3
        carrying = false
    update_route()

func _physics_process(delta: float) -> void:
    if not testing:
        walk(direction(), delta)

func approach(stop: Vector2) -> void:
    for i in range(200):
        if location.distance_to(stop) < .15 or finished:
            return
        walk(location.direction_to(stop), .025)

func verify() -> void:
    approach(Vector2(-8,0))
    approach(Vector2(0,0))
    assert(location.x < -6 and not carrying and delivered == 0)
    reset()
    for i in range(3):
        approach(PICKUPS[i])
        assert(carrying)
        if i == 2:
            approach(Vector2(8, 4.5))
        approach(LOCKERS[i])
        assert(delivered == i+1)
    var last := location
    walk(Vector2.RIGHT, .025)
    assert(finished and location == last)
