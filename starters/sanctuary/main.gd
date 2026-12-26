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
    env.environment.ambient_light_energy = 0.37
    add_child(env)
    var light := DirectionalLight3D.new()
    add_child(light)
    light.rotation_degrees = Vector3(-55,-32,0)
    light.light_energy = 0.58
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

const PINS=[Vector3(-5,.95,3),Vector3(-5,.95,-3),Vector3(3,.95,-3),Vector3(3,.95,3)]
const DIRS=[Vector3.RIGHT,Vector3.BACK,Vector3.LEFT,Vector3.FORWARD]
var lamps=[]
var angles
var path=[]
var beams=[]
var wings=[]
var moth
var time=0.0
var solved

func build():
    tile(self,Vector3(0,-.18,0),Vector3(20,.36,12),"393259")
    model("entry",Vector3(-8.9,0,3),.64).rotate_y(PI/2)
    model("shrine",Vector3(8,0,3),.79)
    model("altar",Vector3(0,0,-5),.79)
    model("pool",Vector3(-1,0,0),1.27)
    for pos in PINS:
        model("perch",Vector3(pos.x,0,pos.z),.47)
        var turn=Node3D.new()
        add_child(turn)
        turn.position=pos
        lamps.append(turn)
        tile(turn,Vector3(.64,.21,0),Vector3(1.27,.19,.25),"ffcf70")
        for s in [-1,1]:
            tile(turn,Vector3(1.12,.21,s*.16),Vector3(.72,.19,.16),"ffcf70").rotate_y(s*.55)
        var number=Label3D.new()
        add_child(number)
        number.position=pos+Vector3(-.72,1.2,-.48)
        number.billboard=BaseMaterial3D.BILLBOARD_ENABLED
        number.font_size=88
        number.pixel_size=.008
        number.text=str(lamps.size())
    for x in [-8,7]:
        model("lamp",Vector3(x,0,-4),.74)
    moth=Node3D.new()
    add_child(moth)
    for s in [-1,1]:
        var wing=Node3D.new()
        moth.add_child(wing)
        wings.append(wing)
        tile(wing,Vector3(.228*s,0,-.116),Vector3(.412,.066,.287),"a94784").rotation.y=s*.4
        tile(wing,Vector3(.167*s,.012,.148),Vector3(.26,.063,.207),"ed9666").rotation.y=-s*.42
        tile(wing,Vector3(.29*s,.049,-.133),Vector3(.102,.036,.114),"ffdb95")
        tile(moth,Vector3(.081*s,0,-.291),Vector3(.033,.054,.192),"ffcf93").rotation.y=-s*.54
    tile(moth,Vector3.ZERO,Vector3(.12,.19,.53),"fbe994")
    hint.text="Keys 1–4   Rotate lanterns clockwise     •     Reach the shrine via all four     •     R   Reset"

func reset():
    angles=[0,2,3,1]
    route()

func route():
    for beam in beams: beam.free()
    beams.clear()
    path=[Vector3(-9,.95,3),PINS[0]]
    solved=false
    for i in range(4):
        lamps[i].rotation.y=-angles[i]*PI/2
        if path.size()!=i+2: continue
        var end=PINS[i+1] if i<3 else Vector3(8,.95,3)
        if (end-PINS[i]).normalized()==DIRS[angles[i]]:
            path.append(end)
            solved=i==3
    for i in range(path.size()-1):
        var size=(path[i+1]-path[i]).abs()+Vector3(.1,.1,.1)
        beams.append(tile(self,(path[i]+path[i+1])*.5,size,"80fbe4"))
    time=0
    animate(0)
    hud.text="MOTH SANCTUARY    /    "+str(path.size()-2)+" of 4 lanterns aligned"
    if solved: hud.text="The moth reaches the shrine!    /    R to replay"

func animate(dt):
    time+=dt
    var t=minf(time*.75,path.size()-1.001) if solved else fmod(time*.75,path.size()-1)
    moth.position=path[int(t)].lerp(path[int(t)+1],fmod(t,1))+Vector3.UP*.56
    wings[0].rotation.z=sin(time*17)*.78
    wings[1].rotation.z=-wings[0].rotation.z

func _process(dt):
    if not testing: animate(dt)

func play(key):
    if key<KEY_1 or key>KEY_4 or solved: return
    var i=key-KEY_1
    angles[i]=(angles[i]+1)%4
    route()

func verify():
    for i in range(3): play(KEY_1)
    animate(.74)
    await capture()
    assert(path.size()==3)
    for key in [KEY_2,KEY_2,KEY_3,KEY_3,KEY_4,KEY_4,KEY_4]: play(key)
    assert(solved and beams.size()==5)
    for i in range(420): animate(1.0/60)
    reset()
    assert(not solved and beams.size()==1)
    finish()
