extends Node3D
## Shared field, camera and controls for the 3D starter projects.
var hud := Label.new()
var guide := Label.new()
var testing := false
var finished := false
var accent := Color("ffcf65")

func box(at: Vector3, size: Vector3, color: String, glow := false) -> MeshInstance3D:
    var node := MeshInstance3D.new()
    var shape := BoxMesh.new()
    shape.size = size
    node.mesh = shape
    var paint := StandardMaterial3D.new()
    paint.albedo_color = Color(color)
    if glow:
        paint.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
        node.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    node.material_override = paint
    add_child(node)
    node.position = at
    return node

func tint(node: MeshInstance3D, color: String) -> void:
    (node.material_override as StandardMaterial3D).albedo_color = Color(color)

func xyz(point: Vector2, height := 0.0) -> Vector3:
    return Vector3(point.x, height, point.y)

func model(slug: String, point: Vector2, factor := 1.0, height := 0.0) -> Node3D:
    var asset := load("res://art/" + slug + ".glb") as PackedScene
    var node := asset.instantiate() as Node3D
    add_child(node)
    node.position = xyz(point, height)
    node.scale = Vector3.ONE * factor
    return node

func line(a: Vector2, b: Vector2, y: float, width: float, color: String) -> MeshInstance3D:
    var dash := box(xyz((a+b)*.5, y), Vector3(a.distance_to(b), .025, width), color, true)
    dash.rotation.y = -(b-a).angle()
    return dash

func tag(point: Vector2, message: String, height := 1.2) -> Label3D:
    var label := Label3D.new()
    label.text = message
    label.font_size = 52
    label.outline_size = 14
    label.pixel_size = .009
    label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
    label.no_depth_test = true
    add_child(label)
    label.position = xyz(point, height)
    return label

func field(color: String, edge: String, controls: String) -> void:
    var world := WorldEnvironment.new()
    world.environment = Environment.new()
    world.environment.background_mode = Environment.BG_COLOR
    world.environment.background_color = Color("0d1829")
    world.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    world.environment.ambient_light_color = Color("f4edff")
    world.environment.ambient_light_energy = .52
    add_child(world)
    var sun := DirectionalLight3D.new()
    add_child(sun)
    sun.rotation_degrees = Vector3(-55, -30, 0)
    sun.shadow_enabled = true
    sun.light_energy = .45
    var camera := Camera3D.new()
    add_child(camera)
    camera.projection = Camera3D.PROJECTION_ORTHOGONAL
    camera.size = 14.2
    camera.position = Vector3(0, 20, 13)
    camera.look_at(Vector3.ZERO)
    camera.current = true
    box(Vector3(0, -.38, 0), Vector3(21.2, .46, 13.8), edge)
    box(Vector3(0, -.11, 0), Vector3(21, .22, 13.6), color)
    var layer := CanvasLayer.new()
    add_child(layer)
    for label: Label in [hud, guide]:
        layer.add_child(label)
        label.position = Vector2(0, 10 if label == hud else 557)
        label.size = Vector2(960, 32)
        label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
        label.add_theme_font_size_override("font_size", 22 if label == hud else 17)
    hud.add_theme_color_override("font_color", accent)
    guide.text = controls + "       /       R   Restart"
    testing = "--verify" in OS.get_cmdline_user_args()
    if testing:
        capture.call_deferred()

func capture() -> void:
    await get_tree().physics_frame
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png") == OK)
    call("verify")
    assert(finished)
    call("reset")
    assert(not finished)
    print("FIELD PLAYTHROUGH OK ", ProjectSettings.get_setting("application/config/name"))
    get_tree().quit()

func direction() -> Vector2:
    var axes := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
    axes += Vector2(int(Input.is_key_pressed(KEY_D))-int(Input.is_key_pressed(KEY_A)),
        int(Input.is_key_pressed(KEY_S))-int(Input.is_key_pressed(KEY_W)))
    return axes.limit_length()

func _unhandled_key_input(event: InputEvent) -> void:
    if not testing and event is InputEventKey and event.pressed and not event.echo:
        if event.keycode == KEY_R:
            call("reset")
        elif not finished and has_method("press"):
            call("press", event.keycode)
