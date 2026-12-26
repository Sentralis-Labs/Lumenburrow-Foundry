extends Node3D

const TOOLS = ["fork", "basket", "hook"]
var pivot = Node3D.new()
var telescope = Node3D.new()
var wrist = Node3D.new()
var attachments = []
var selected = 0
var angle = 15.0
var reach = 0.6

func model(slug):
    var doc = GLTFDocument.new()
    var state = GLTFState.new()
    if doc.append_from_file("res://models/liftjaw/" + slug + ".glb", state) != OK:
        push_error(slug)
    return doc.generate_scene(state)

func pose(degrees, extension, tool):
    angle = clampf(degrees, 0, 52)
    reach = clampf(extension, 0, 2.1)
    selected = posmod(tool, TOOLS.size())
    pivot.rotation_degrees.z = angle
    telescope.position.x = 0.64 + reach
    wrist.rotation_degrees.z = -angle
    for i in range(TOOLS.size()):
        attachments[i].visible = i == selected

func _ready():
    add_child(model("carrier"))
    add_child(pivot)
    pivot.position = Vector3(-1.403, 1.744, 0)
    var housing = model("arm")
    pivot.add_child(housing)
    housing.position = Vector3(1.516, -0.209, 0)
    pivot.add_child(telescope)
    var inner = model("slide")
    telescope.add_child(inner)
    inner.position = Vector3(1.441,-0.142,0)
    telescope.add_child(wrist)
    wrist.position.x = 2.882
    for slug in TOOLS:
        var item = model(slug)
        wrist.add_child(item)
        item.position = Vector3(0.484,-0.466,0)
        attachments.append(item)
    pose(angle, reach, selected)
    var camera = Camera3D.new()
    add_child(camera)
    camera.position = Vector3(10,6.5,15)
    camera.look_at(Vector3(2.1,2.9,0))
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.size = 10.3
    var lamp = DirectionalLight3D.new()
    add_child(lamp)
    lamp.rotation_degrees = Vector3(-39,-31,0)
    var env = Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("314044")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color.WHITE
    env.ambient_light_energy = 0.56
    camera.environment = env

func _process(delta):
    pose(angle + Input.get_axis("ui_down","ui_up") * delta * 25,
        reach + Input.get_axis("ui_left","ui_right") * delta * 1.2, selected)

func _unhandled_key_input(event):
    if event.pressed and not event.echo and event.keycode == KEY_SPACE:
        pose(angle, reach, selected + 1)
