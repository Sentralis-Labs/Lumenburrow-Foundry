extends Node3D
## Collect the three beacons on the far side of the terminal.
const START := Vector3(0,0,4)
const GOALS := [Vector3(0,0,-3),Vector3(-5,0,-3),Vector3(5,0,-3)]
var tug := CharacterBody3D.new()
var markers: Array[Node3D] = []
var tally := 0
var hud := Label.new()
var testing := false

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

func collider(parent: CollisionObject3D, at: Vector3, extent: Vector3) -> void:
    var hit := CollisionShape3D.new()
    var shape := BoxShape3D.new()
    shape.size = extent
    hit.shape = shape
    parent.add_child(hit)
    hit.position = at

func _ready() -> void:
    var env := WorldEnvironment.new()
    env.environment = Environment.new()
    env.environment.background_mode = Environment.BG_COLOR
    env.environment.background_color = Color("100d26")
    env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.environment.ambient_light_color = Color("f1e3ff")
    env.environment.ambient_light_energy = 0.85
    add_child(env)
    var light := DirectionalLight3D.new()
    add_child(light)
    light.rotation_degrees = Vector3(-55,-32,0)
    light.shadow_enabled = true
    var camera := Camera3D.new()
    add_child(camera)
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.size = 15
    camera.position = Vector3(0,20,12)
    camera.look_at(Vector3.ZERO)
    camera.current = true
    var walls := StaticBody3D.new()
    add_child(walls)
    tile(self,Vector3(0,-0.13,0),Vector3(16,.25,13),"242342")
    for x in range(-7,8):
        tile(self,Vector3(x,0,0),Vector3(.025,.01,13),"434067")
    for z in range(-6,7):
        tile(self,Vector3(0,0,z),Vector3(16,.01,.025),"434067")
    for side in [-1,1]:
        model("pressure",Vector3(3*side,0,0),1)
        model("window",Vector3(6*side,0,0),1)
        collider(walls,Vector3(4.4*side,1,0),Vector3(6.96,2,.68))
        var edge := Vector3(7.67*side,.27,0)
        tile(self,edge,Vector3(.34,.54,13),"674eaf")
        collider(walls,edge,Vector3(.34,1,13))
        var end := Vector3(0,.24,side*6.21)
        tile(self,end,Vector3(15,.48,.42),"4a3a83")
        collider(walls,end,Vector3(15,1,.42))
        tile(self,Vector3(side*.83,.02,2.91),Vector3(.08,.025,5),"24ded4")
        for i in range(5):
            tile(self,Vector3(side*7.66,.55,-5+i*2.5),Vector3(.25,.03,.91),"fc598c")
        var stand := Vector3(side*5.43,0,3.56)
        model("bus" if side<0 else "freight",stand,1)
        collider(walls,stand+Vector3(0,.75,0),Vector3(2.55,1.5,4.83))
        model("console",Vector3(side*2.62,0,1.15),.83)
        collider(walls,Vector3(side*2.62,.6,1.15),Vector3(1.36,1.2,.99))
    model("portal",Vector3.ZERO,1)
    for at in GOALS:
        var beacon := Node3D.new()
        add_child(beacon)
        beacon.position = at
        tile(beacon,Vector3(0,.09,0),Vector3(1.34,.16,1.34),"b3447c")
        var gem := tile(beacon,Vector3(0,.93,0),Vector3(.67,.67,.67),"ffbf37")
        gem.rotation_degrees = Vector3(40,30,30)
        markers.append(beacon)
    add_child(tug)
    tug.motion_mode = CharacterBody3D.MOTION_MODE_FLOATING
    collider(tug,Vector3(0,.42,0),Vector3(1.28,.84,1.82))
    var vehicle := model("tug",Vector3.ZERO,.51)
    vehicle.rotation.y = PI
    vehicle.reparent(tug,false)
    var layer := CanvasLayer.new()
    add_child(layer)
    layer.add_child(hud)
    hud.position = Vector2(32,16)
    hud.add_theme_font_size_override("font_size",23)
    hud.add_theme_color_override("font_color",Color("ffebbb"))
    var help := Label.new()
    layer.add_child(help)
    help.position = Vector2(32,553)
    help.text = "WASD or arrows    Drive          R    Restart          Collect all three gold beacons"
    help.add_theme_font_size_override("font_size",18)
    reset()
    testing = "--verify" in OS.get_cmdline_user_args()
    if testing:
        verify.call_deferred()

func reset() -> void:
    tug.position = START
    for beacon in markers:
        beacon.show()
    tally = 0
    update_score()

func update_score() -> void:
    hud.text = "ORBITAL DISPATCH    /    APRON 03                     BEACONS   %d / 3" % tally
    if tally == 3:
        hud.text = "CARGO ROUTE CLEAR      /      3 OF 3      /      R TO REPLAY"

func drive(direction: Vector2, delta: float) -> void:
    if tally==3:
        return
    var hit := tug.move_and_collide(Vector3(direction.x,0,direction.y)*delta*5)
    if hit:
        tug.move_and_collide(hit.get_remainder().slide(hit.get_normal()))
    for beacon in markers:
        if beacon.visible and tug.position.distance_to(beacon.position)<.91:
            beacon.hide()
            tally += 1
            update_score()

func _physics_process(delta: float) -> void:
    if testing:
        return
    if Input.is_key_pressed(KEY_R):
        reset()
        return
    var direction := Vector2(Input.get_axis("ui_left","ui_right"),Input.get_axis("ui_up","ui_down"))
    direction += Vector2(int(Input.is_key_pressed(KEY_D))-int(Input.is_key_pressed(KEY_A)),int(Input.is_key_pressed(KEY_S))-int(Input.is_key_pressed(KEY_W)))
    drive(direction.limit_length(),delta)
    for beacon in markers:
        beacon.get_child(1).rotate_y(delta)

func verify() -> void:
    await get_tree().physics_frame
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png")==OK)
    for i in range(30): drive(Vector2.RIGHT,.02)
    for i in range(55): drive(Vector2.UP,.02)
    assert(tug.position.z>1 and tally==0)
    reset()
    for i in range(70): drive(Vector2.UP,.02)
    assert(tally==1)
    for i in range(50): drive(Vector2.LEFT,.02)
    for i in range(100): drive(Vector2.RIGHT,.02)
    assert(tally==3)
    var last := tug.position
    drive(Vector2.UP,0.1)
    assert(last==tug.position)
    reset()
    assert(tally==0 and tug.position==START and markers[0].visible)
    print("DISPATCH PLAYTHROUGH OK")
    get_tree().quit()
