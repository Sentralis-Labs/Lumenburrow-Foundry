extends Node2D
const ART := ["bow", "arrow", "quiver", "flag", "cup"]
var images := {}
var testing := false

func _ready() -> void:
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for key in ART:
        images[key] = load("res://art/" + key + ".png")
    testing = "--verify" in OS.get_cmdline_user_args()
    reset()
    if testing:
        verify.call_deferred()

func label(x: float, y: float, value: String, size: int, tint: String) -> void:
    draw_string(ThemeDB.fallback_font, Vector2(x, y), value, HORIZONTAL_ALIGNMENT_LEFT, -1, size, Color(tint))

func block(x: float, y: float, w: float, h: float, tint: String) -> void:
    draw_rect(Rect2(x, y, w, h), Color(tint))

func icon(key: String, x: float, y: float, size: float) -> void:
    draw_texture_rect(images[key], Rect2(x - size / 2, y - size / 2, size, size), false)

func press(key: Key) -> void:
    var event := InputEventKey.new()
    event.keycode = key
    event.pressed = true
    _unhandled_key_input(event)

func capture() -> void:
    queue_redraw()
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png") == OK)

func finish() -> void:
    print("PLAYTHROUGH OK ", ProjectSettings.get_setting("application/config/name"))
    get_tree().quit()

const WINDS := [45, -60, 28, -38, 75, -55]
const FLIGHT := 0.5
var elapsed := 0.0
var aim := 480.0
var flight := 0.0
var points := 0
var scores: Array[int] = []

func reset() -> void:
    elapsed = 0
    aim = 480
    flight = 0
    points = 0
    scores.clear()
    queue_redraw()

func target_x(time: float) -> float:
    return 480 + 242 * sin(time * 0.85 - 0.5)

func drift() -> int:
    return WINDS[mini(scores.size(), 5)]

func advance(delta: float, steering: float) -> void:
    if scores.size() == 6:
        return
    if flight > 0:
        if delta >= flight:
            var miss := absf(aim + drift() - target_x(elapsed + flight))
            var value := maxi(0, 10 - int(miss / 7))
            scores.append(value)
            points += value
        flight = maxf(0, flight - delta)
    else:
        aim = clampf(aim + steering * delta * 370, 105, 855)
    elapsed += delta
    queue_redraw()

func _process(delta: float) -> void:
    if not testing:
        advance(delta, Input.get_axis("ui_left", "ui_right"))

func _unhandled_key_input(event: InputEvent) -> void:
    if event.is_pressed() and not event.is_echo():
        match (event as InputEventKey).keycode:
            KEY_R: reset()
            KEY_SPACE:
                if flight == 0 and scores.size() < 6:
                    flight = FLIGHT

func _draw() -> void:
    block(0, 0, 960, 600, "172d30")
    label(48, 58, "TOURNAMENT   /   WIND TRIALS", 30, "ffebbd")
    label(745, 57, "%02d  /  60" % points, 30, "ffe07a")
    block(40, 90, 880, 428, "b4ddce")
    for i in range(13):
        var x := 40 + 70 * i
        draw_colored_polygon(PackedVector2Array([Vector2(x, 127 + (i % 3) * 16), Vector2(x + 65, 222), Vector2(x - 65, 222)]), Color("548373"))
    block(0, 90, 40, 428, "172d30")
    block(920, 90, 40, 428, "172d30")
    for i in range(6):
        block(40, 218 + 50 * i, 880, 50, "537151" if i % 2 else "63825c")
    for x in [88, 872]:
        icon("flag", x, 235, 80)
    var center := Vector2(target_x(elapsed), 210)
    block(center.x - 6, 251, 12, 46, "512f24")
    for i in range(5):
        draw_circle(center, 70 - i * 14, Color(["263b47","fff3d8","d95a46","fff3d8","edba4b"][i]))
    draw_dashed_line(Vector2(aim, 430), Vector2(aim, 210), Color("fcf5cb"), 2, 8)
    draw_circle(Vector2(aim, 210), 11, Color("132734"), false, 3)
    draw_circle(Vector2(aim, 210), 4, Color("fffdf6"))
    icon("bow", aim, 455, 98)
    if flight > 0:
        var t := 1 - flight / FLIGHT
        draw_line(Vector2(aim, 434), Vector2(aim + drift() * t, 434 - 224 * t), Color("fce586"), 3)
        icon("arrow", aim + drift() * t, 434 - 224 * t, 48)
    block(55, 103, 212, 42, "172d30")
    label(70, 132, "DRIFT    %s%d px" % ["+" if drift() > 0 else "", drift()], 20, "fff5da")
    icon("quiver", 94, 456, 76)
    for i in range(6):
        block(637 + i * 44, 105, 38, 36, "223a3b")
        label(644 + i * 44, 131, "%02d" % scores[i] if i < scores.size() else "--", 18, "ffdf7e")
    label(49, 561, "Left / Right   Aim        Space   Shoot        Flight   0.5 s        R   Restart", 20, "c8ded1")
    if scores.size() == 6:
        block(223, 298, 514, 98, "172d30")
        icon("cup", 287, 347, 78)
        label(350, 344, "ROUND OVER    %d / 60" % points, 25, "ffdf7e")
        label(351, 374, "Press R to shoot again", 17, "fff3d8")

func verify() -> void:
    advance(0.4, 1)
    press(KEY_SPACE)
    advance(0.22, 0)
    await capture()
    press(KEY_SPACE)
    assert(flight < 0.3)
    advance(0.4, 0)
    assert(scores.size() == 1)
    press(KEY_R)
    for i in range(6):
        var wanted := target_x(elapsed + 2.5) - drift()
        for tick in range(120):
            var direction := signf(wanted - aim) if absf(wanted - aim) > 3.1 else 0.0
            advance(1.0 / 60.0, direction)
        press(KEY_SPACE)
        advance(0.5, 0)
    assert(points == 60 and scores.size() == 6)
    press(KEY_SPACE)
    assert(flight == 0)
    press(KEY_R)
    advance(1.0, -1)
    press(KEY_SPACE)
    advance(0.6, 0)
    assert(scores[0] == 0)
    press(KEY_R)
    assert(scores.is_empty() and points == 0 and elapsed == 0)
    finish()
