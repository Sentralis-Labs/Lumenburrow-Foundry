extends Node3D

const LOADS = ["tv","washer","radio","oven","fan","vacuum"]
const BED = 0.375
var piston = AnimatableBody3D.new()
var load_body
var scraps = Node3D.new()
var active = 0
var height = 0.0
var direction = 0
var broken = false
var elapsed = 0.0

func read_glb(pack, slug):
    var doc = GLTFDocument.new()
    var state = GLTFState.new()
    if doc.append_from_file("res://models/" + pack + "/" + slug + ".glb", state) != OK:
        push_error("Missing " + pack + "." + slug)
        return null
    return doc.generate_scene(state)


func collider(parent, center, size):
    var part = CollisionShape3D.new()
    part.shape = BoxShape3D.new()
    part.shape.size = size
    parent.add_child(part)
    part.position = center

func reload(index):
    if is_instance_valid(load_body):
        load_body.free()
    for bit in scraps.get_children():
        bit.free()
    direction = 0
    broken = false
    elapsed = 0
    active = index
    piston.position.y = 2.0
    load_body = StaticBody3D.new()
    add_child(load_body)
    load_body.position.y = BED
    var model = read_glb("junkbin", LOADS[index])
    load_body.add_child(model)
    var mesh = model.find_children("*","MeshInstance3D",true,false)[0]
    var bounds = (load_body.global_transform.affine_inverse() * mesh.global_transform) * mesh.get_aabb()
    height = bounds.size.y
    collider(load_body, bounds.get_center(), bounds.size)

func start():
    if direction == 0 and not broken:
        direction = -1

func shatter():
    var mesh = load_body.find_children("*","MeshInstance3D",true,false)[0]
    var arrays = mesh.mesh.surface_get_arrays(0)
    var vertices = arrays[Mesh.ARRAY_VERTEX]
    var colors = arrays[Mesh.ARRAY_COLOR]
    var indices = arrays[Mesh.ARRAY_INDEX]
    var indexed = indices != null and indices.size() > 0
    var count = indices.size() if indexed else vertices.size()
    # Each voxel box in this pack is twelve consecutive triangles.
    for i in range(0,count,36):
        var first = indices[i] if indexed else i
        var bounds = AABB(vertices[first],Vector3.ZERO)
        for j in range(i,i+36):
            bounds = bounds.expand(vertices[indices[j] if indexed else j])
        var bit = MeshInstance3D.new()
        bit.mesh = BoxMesh.new()
        bit.mesh.size = bounds.size
        bit.material_override = StandardMaterial3D.new()
        bit.material_override.albedo_color = colors[first]
        scraps.add_child(bit)
        var origin = bounds.get_center()
        bit.position = origin + Vector3.UP * BED
        bit.set_meta("origin",origin)
        bit.set_meta("extent",bounds.size)
    load_body.free()
    broken = true

func compress():
    var ratio = clampf((piston.position.y - BED) / height, 0.01, 1.0)
    for i in range(scraps.get_child_count()):
        var bit = scraps.get_child(i)
        var origin = bit.get_meta("origin")
        var extent = bit.get_meta("extent")
        var col = i % 5
        var row = floori(i / 5.0)
        var h = minf(.105, extent.y)
        var target = Vector3((col-2)*.371,BED+h*.5,(row-1.5)*.31)
        var mix = 1.0 - ratio
        bit.mesh.size = extent.lerp(Vector3(minf(.32,extent.x),h,minf(.27,extent.z)),mix)
        bit.mesh.size.y = minf(extent.y * ratio, bit.mesh.size.y)
        bit.position = origin.lerp(target,mix)
        bit.position.y = BED + origin.y * ratio
        if ratio * height <= .12501:
            bit.position = target
            bit.mesh.size = Vector3(minf(.32,extent.x),h,minf(.27,extent.z))

func _physics_process(delta):
    if direction == 0:
        if broken:
            elapsed += delta
            if elapsed > 2.0 and scraps.get_child_count() > 0:
                for bit in scraps.get_children():
                    bit.free()
        return
    var stop = .5 if direction < 0 else 2.0
    piston.position.y = move_toward(piston.position.y,stop,delta*1.4)
    if direction < 0:
        if piston.position.y <= BED + height and not broken:
            shatter()
        if broken:
            compress()
    if is_equal_approx(piston.position.y,stop):
        direction = 1 if direction < 0 else 0

func _ready():
    add_child(scraps)
    var frame = StaticBody3D.new()
    add_child(frame)
    frame.add_child(read_glb("ramworks","frame"))
    collider(frame,Vector3(0,BED/2,0),Vector3(3.25,BED,2))
    for sign_x in [-1,1]:
        collider(frame,Vector3(1.375*sign_x,1.5625,0),Vector3(.5,2.375,1.625))
    collider(frame,Vector3(0,3,0),Vector3(3.25,.5,2))
    piston.sync_to_physics = false
    add_child(piston)
    piston.add_child(read_glb("ramworks","piston"))
    collider(piston,Vector3(0,.1875,0),Vector3(2,.375,1.5))
    reload(0)
    var camera = Camera3D.new()
    add_child(camera)
    camera.position = Vector3(3.1, 3.65, 8.6)
    camera.look_at(Vector3(0, 2.18, 0))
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
    if event.keycode == KEY_SPACE:
        start()
    elif event.keycode == KEY_R:
        reload(active)
    elif event.keycode == KEY_N:
        reload((active + 1) % LOADS.size())
