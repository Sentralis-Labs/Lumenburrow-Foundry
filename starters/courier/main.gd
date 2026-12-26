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
    env.environment.ambient_light_energy = 0.43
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

const GOALS=[Vector3(-6,0,2),Vector3(5,0,-4),Vector3(6,0,3)]
var runner
var stops=[]
var pads=[]
var player
var progress
var time

func build():
    tile(self,Vector3(0,-0.11,0),Vector3(19,.21,12),"68a171")
    for z in [-4,2,3]:
        tile(self,Vector3(0,0,z),Vector3(17,.018,1.59),"e3be83")
    for x in [-6,0,5,6]:
        tile(self,Vector3(x,.006,0),Vector3(1.4,.017,10),"e3be83")
    for j in range(17):
        for z in [-5.66,5.66]:
            tile(self,Vector3(j-8,.29,z),Vector3(.87,.58,.51),"38594a")
    for i in range(3):
        var point=GOALS[i]
        var pad=tile(self,point+Vector3.UP*.052,Vector3(1.82,.094,1.82),"ffd163")
        pads.append(pad)
        var sign=model(["letter","apple","bee"][i],point+Vector3.UP*.17,1.5)
        stops.append(sign)
    for x in [-7.7,-4.1,-2.3,2.4,3.2,7.8]:
        for z in [-2.4,0.25]:
            tile(self,Vector3(x,.28,z),Vector3(.21,.55,.21),"834120")
            tile(self,Vector3(x,.74,z),Vector3(.73,.63,.77),"285f43")
            tile(self,Vector3(x,1.16,z),Vector3(.48,.4,.52),"42894a")
    runner=model("runner",Vector3.ZERO,1)
    player=runner.find_children("*","AnimationPlayer",true,false)[0]
    for name in ["walk","idle"]:
        player.get_animation(name).loop_mode=Animation.LOOP_LINEAR
    hint.text="Arrow keys    Move        •        Follow the gold pads in order        •        R    Restart"

func reset():
    progress=0
    time=28.0
    runner.position=Vector3(0,.02,4)
    runner.rotation.y=0
    for s in stops: s.visible=true
    player.play('idle')
    update_route()

func update_route():
    for i in range(3):
        pads[i].material_override.albedo_color=Color("ffca35" if i==progress else ("448770" if i<progress else "757488"))
    hud.text="COURIER ORIENTEERING       /       "+str(progress)+" of 3 delivered          "+str(ceili(time))+" s"
    if time<=0: hud.text="Route timed out    /    R to retry"
    if progress==3: hud.text="All parcels delivered!    /    R to replay"

func play(_key): pass

func drive(direction,dt):
    if progress==3 or time<=0: return
    time=maxf(0,time-dt)
    var before=runner.position
    var clip="walk" if direction.length()>0 else "idle"
    if player.current_animation!=clip:
        player.play(clip)
    player.speed_scale=3.0 if clip=="walk" else 1.0
    if direction.length()>0:
        var v=Vector3(direction.x,0,direction.y).normalized()
        runner.rotation.y=atan2(v.x,v.z)
        runner.position+=v*2.004*dt
        runner.position.x=clampf(runner.position.x,-8,8)
        runner.position.z=clampf(runner.position.z,-5,5)
        for x in [-7.7,-4.1,-2.3,2.4,3.2,7.8]:
            for z in [-2.4,0.25]:
                if runner.position.distance_to(Vector3(x,0,z))<.49:
                    runner.position=before
    if time>0 and runner.position.distance_to(GOALS[progress])<.81:
        stops[progress].visible=false
        progress+=1
    if progress==3 or time<=0: player.play('idle')
    update_route()

func _process(dt):
    if not testing: drive(Input.get_vector("ui_left","ui_right","ui_up","ui_down"),dt)

func verify():
    drive(Vector2.ZERO,0)
    await capture()
    drive(Vector2.ZERO,29)
    assert(time==0 and progress==0)
    reset()
    for waypoint in [Vector3(0,0,2),GOALS[0],Vector3(0,0,2),Vector3(0,0,-4),GOALS[1],Vector3(6,0,-4),GOALS[2]]:
        for j in range(180):
            var d=waypoint-runner.position
            if d.length()<.11 or progress==3: break
            drive(Vector2(d.x,d.z),.05)
    assert(progress==3)
    reset()
    assert(progress==0 and stops[0].visible)
    finish()
