extends Node3D

var testing = false
var hud = Label.new()
var hint = Label.new()

func model(slug: String, at: Vector3, scale_factor: float) -> Node3D:
    var asset: PackedScene = load("res://art/" + slug + ".glb")
    var node := asset.instantiate() as Node3D
    add_child(node)
    node.position = at
    node.scale = Vector3.ONE * scale_factor
    return node

func tile(parent: Node3D, at: Vector3, extent: Vector3, tint: String) -> MeshInstance3D:
    var node := MeshInstance3D.new()
    var shape := BoxMesh.new()
    shape.size = extent
    node.mesh = shape
    var paint := StandardMaterial3D.new()
    paint.albedo_color = Color(tint)
    node.material_override = paint
    parent.add_child(node)
    node.position = at
    return node

func _ready() -> void:
    var env := WorldEnvironment.new()
    env.environment = Environment.new()
    env.environment.background_mode = Environment.BG_COLOR
    env.environment.background_color = Color("100d26")
    env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.environment.ambient_light_color = Color("f1e3ff")
    env.environment.ambient_light_energy = 0.44
    add_child(env)
    var light := DirectionalLight3D.new()
    add_child(light)
    light.rotation_degrees = Vector3(-55,-32,0)
    light.light_energy = 0.47
    light.shadow_enabled = true
    var camera := Camera3D.new()
    add_child(camera)
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.size = 14.3
    camera.position = Vector3(0,20,12)
    camera.look_at(Vector3.ZERO)
    camera.current = true
    testing = "--verify" in OS.get_cmdline_user_args()
    for label in [hud,hint]:
        add_child(label)
        label.position = Vector2(34,17 if label==hud else 546)
        label.add_theme_font_size_override("font_size",23 if label==hud else 19)
        label.add_theme_color_override("font_color",Color("fff2c5"))
        label.add_theme_constant_override("outline_size",6)
        label.add_theme_color_override("font_outline_color",Color("171a31"))
    build()
    reset()
    if testing: verify.call_deferred()

func _unhandled_key_input(event):
    if event.pressed and not event.echo:
        if event.keycode==KEY_R: reset()
        else: play(event.keycode)

func capture():
    await get_tree().physics_frame
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png")==OK)

func finish():
    print("STARTER PLAYTHROUGH OK")
    get_tree().quit()

const PORTS = [Vector3(-5,0,-2),Vector3(0,0,-3.5),Vector3(3,0,2),Vector3(7,0,2)]
var plane
var gates=[]
var next
var speed
var docked

func build():
    tile(self,Vector3(0,-.15,0),Vector3(30,.295,21),"176b8e")
    for i in range(65):
        tile(self,Vector3((i*17)%23-11,.001,(i*7)%15-7),Vector3(.43+i%3*.2,.004,.046),"3898af")
    plane=model("biplane",Vector3.ZERO,.44)
    for i in range(4):
        var pair=[]
        for s in [-1,1]:
            var p=PORTS[i]+(Vector3.RIGHT if i%2==0 else Vector3.BACK)*s*1.34
            tile(self,p+Vector3.UP*.106,Vector3(.53,.201,.53),"fbf2db")
            pair.append(tile(self,p+Vector3.UP*.44,Vector3(.339,.52,.339),"cf335a"))
        gates.append(pair)
    for z in [-3,0,3]: model("pier",Vector3(9.8,-.16,z),1)
    model("counter",Vector3(10,.249,-2),.72)
    hint.text="← →   Steer       ↑   Throttle       ↓   Brake       Gold gate first       R   Restart"

func reset():
    next=0
    speed=0.0
    docked=false
    plane.position=Vector3(-5,0,4)
    plane.rotation.y=PI
    display()

func display():
    for i in range(4):
        for marker in gates[i]:
            marker.material_override.albedo_color=Color("ffd236" if i==next else ("44dfac" if i<next else "df4161"))
    hud.text="SEAPLANE TAXI     /     Gate "+str(next+1)+" of 4       %.1f m/s" % speed
    if next==3: hud.text="DOCK     /     Brake below 0.6 m/s       %.1f m/s" % speed
    if docked: hud.text="Moored safely!      R to replay"

func play(_key): pass

func _process(dt):
    if testing or docked: return
    plane.rotation.y-=Input.get_axis("ui_left","ui_right")*dt*2.4
    var power=Input.get_axis("ui_down","ui_up")
    speed=clampf(speed+dt*(power*3.6-.38),0,4)
    move(dt)

func move(dt):
    if docked: return
    plane.position+=plane.basis.z.normalized()*dt*speed
    plane.position.x=clampf(plane.position.x,-9,7.2)
    plane.position.z=clampf(plane.position.z,-5.5,5.5)
    if plane.position.distance_to(PORTS[next])<.94:
        if next<3: next+=1
        elif speed<.6:
            docked=true
            speed=0
    display()

func verify():
    await capture()
    speed=2
    for i in range(4):
        var delta=PORTS[i]-plane.position
        plane.rotation.y=atan2(delta.x,delta.z)
        for k in range(100):
            if plane.position.distance_to(PORTS[i])<.15: break
            move(.05)
        assert(next==min(i+1,3) and not docked)
    speed=.3
    move(.05)
    assert(docked)
    reset()
    assert(next==0 and speed==0 and not docked)
    finish()
