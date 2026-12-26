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
    env.environment.ambient_light_energy = 0.32
    add_child(env)
    var light := DirectionalLight3D.new()
    add_child(light)
    light.rotation_degrees = Vector3(-55,-32,0)
    light.light_energy = 0.38
    light.shadow_enabled = true
    var camera := Camera3D.new()
    add_child(camera)
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.size = 16.8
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

const LAND=[Vector2i(-2,-1),Vector2i(0,1),Vector2i(2,-1)]
const DIR={KEY_LEFT:Vector2i.LEFT,KEY_RIGHT:Vector2i.RIGHT,KEY_UP:Vector2i.UP,KEY_DOWN:Vector2i.DOWN}
var sites={}
var probe
var here
var steps
var observations

func point(v):
    return Vector3(v.x*2.6,0,v.y*2.2)

func build():
    tile(self,Vector3(0,-.23,0),Vector3(21,.44,13.15),"ba6743")
    for x in range(-3,4):
        for y in range(-2,3):
            tile(self,point(Vector2i(x,y)),Vector3(2.54,.07,2.14),"e6ae71" if (x+y)%2==0 else "d28c52")
    for i in range(3):
        model(["needle","hoodoo","fin"][i],point(LAND[i]),.57)
        for offset in [Vector2i.RIGHT,Vector2i.DOWN]:
            var pos=LAND[i]+offset
            sites[pos]=tile(self,point(pos)+Vector3.UP*.08,Vector3(1.18,.086,1.18),"39587f")
    for j in range(3):
        model(["cap","shelf","arch"][j],Vector3(j*6-6,0,-6.04),.41)
    probe=Node3D.new()
    add_child(probe)
    tile(probe,Vector3(0,.23,0),Vector3(.75,.33,.75),"26364c")
    tile(probe,Vector3(0,.87,0),Vector3(.11,1.22,.11),"f6ecce")
    tile(probe,Vector3(.38,1.28,0),Vector3(.69,.42,.18),"c62251")
    hint.text="Arrows    Move     •     Survey all six blue pads before steps run out     •     R    Restart"

func reset():
    steps=18
    observations=[]
    here=Vector2i(-3,2)
    for pad in sites.values(): pad.material_override.albedo_color=Color("39587f")
    display()

func display():
    probe.position=point(here)
    hud.text="MESA SURVEY      /      "+str(observations.size())+" of 6 bearings         "+str(steps)+" steps"
    if observations.size()==6: hud.text="Three landmarks mapped    /    R to replay"
    elif not steps: hud.text="Out of steps    /    R to retry"

func play(key):
    if not steps or observations.size()==6 or not DIR.has(key): return
    var to=here+DIR[key]
    if to in LAND or abs(to.x)>3 or abs(to.y)>2: return
    here=to
    steps-=1
    if sites.has(here) and here not in observations:
        observations.append(here)
        sites[here].material_override.albedo_color=Color("30cb94")
    display()

func verify():
    await capture()
    play(KEY_LEFT)
    assert(steps==18)
    for i in range(9):
        play(KEY_RIGHT)
        play(KEY_LEFT)
    assert(not steps)
    reset()
    for key in [KEY_RIGHT,KEY_UP,KEY_UP,KEY_RIGHT,KEY_UP,KEY_RIGHT,KEY_RIGHT,KEY_DOWN,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,KEY_RIGHT,KEY_UP,KEY_UP,KEY_RIGHT,KEY_UP]:
        play(key)
    assert(observations.size()==6 and steps==1)
    reset()
    assert(observations.is_empty())
    finish()
