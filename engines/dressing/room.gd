extends Node3D

const PINS = ["letter", "apple", "compass", "bee", "ribbon", "rail"]
const TOPS = ["fragile", "cold", "express", "bow", "hive", "sprout"]
var sockets = []
var actors = []
var chosen = [0, 0]

func read_glb(pack, slug):
    var doc = GLTFDocument.new()
    var state = GLTFState.new()
    if doc.append_from_file("res://models/" + pack + "/" + slug + ".glb", state) != OK:
        push_error("Missing " + pack + "." + slug)
        return null
    return doc.generate_scene(state)

func equip(actor, slot, index):
    var socket = sockets[actor][slot]
    var item = null
    if index >= 0:
        item = read_glb("postpin" if slot == 0 else "giftwrap", [PINS, TOPS][slot][index])
        if item == null:
            return false
        item.scale = Vector3.ONE * (0.085 if slot == 0 else 0.16)
        if slot == 0:
            item.rotation.x = PI/2
            item.position = Vector3(0, 0.325, 0.209) if actor == 0 else Vector3(0, 0.366, 0.191)
        else:
            item.position = Vector3(0, 0.159 if actor == 0 else 0.090, 0.004)
    for old in socket.get_children():
        old.free()
    if item != null:
        socket.add_child(item)
    return true

func _ready():
    for actor in range(2):
        var model = read_glb("couriers", ["runner", "clerk"][actor])
        add_child(model)
        model.position.x = actor * 0.95 - 0.475
        var bones = model.find_children("*", "Skeleton3D", true, false)[0]
        var player = model.find_children("*", "AnimationPlayer", true, false)[0]
        actors.append([bones, player])
        sockets.append([])
        for joint in ["head", "parcel"]:
            var socket = BoneAttachment3D.new()
            bones.add_child(socket)
            socket.bone_name = joint
            sockets[actor].append(socket)
        for slot in range(2):
            equip(actor, slot, actor)
        player.get_animation("walk").loop_mode = Animation.LOOP_LINEAR
        player.play("walk")
    var camera = Camera3D.new()
    add_child(camera)
    camera.position = Vector3(0, 1.4, 3.25)
    camera.look_at(Vector3(0, 0.95, 0))
    camera.fov = 36
    var lamp = DirectionalLight3D.new()
    add_child(lamp)
    lamp.rotation_degrees = Vector3(-32, -25, 0)
    lamp.light_energy = 1.04
    var env = Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("314044")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color.WHITE
    env.ambient_light_energy = 0.48
    camera.environment = env

func _unhandled_key_input(event):
    if not event.pressed or event.echo:
        return
    if event.keycode == KEY_C:
        for actor in range(2):
            for slot in range(2):
                equip(actor, slot, -1)
    if event.keycode in [KEY_H, KEY_P]:
        var slot = 0 if event.keycode == KEY_H else 1
        chosen[slot] = (chosen[slot] + 1) % 6
        for actor in range(2):
            equip(actor, slot, (chosen[slot] + actor) % 6)
