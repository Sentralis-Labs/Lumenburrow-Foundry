extends Node2D
const ART := ["frog", "lily", "firefly", "willow", "reeds", "lamps"]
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

const SPEED := [0.0, 0.92, -1.17, 1.44]
const PHASE := [0.0, 0.0, 2.1, 4.3]
var elapsed := 0.0
var bank := 0
var splashes := 0
var cooldown := 0.0

func reset() -> void:
    elapsed = 0.0
    bank = 0
    splashes = 0
    cooldown = 0.0
    queue_redraw()

func pad(row: int) -> float:
    if row == 0 or row == 4:
        return 480.0
    return 480.0 + 235.0 * sin(SPEED[row] * elapsed + PHASE[row])

func advance(delta: float) -> void:
    if bank != 4:
        elapsed += delta
        cooldown = maxf(0.0, cooldown - delta)
        queue_redraw()

func _process(delta: float) -> void:
    if not testing:
        advance(delta)

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    match (event as InputEventKey).keycode:
        KEY_R: reset()
        KEY_UP, KEY_SPACE:
            if bank == 4 or cooldown > 0:
                return
            if absf(pad(bank) - pad(bank + 1)) <= 68:
                bank += 1
            else:
                splashes += 1
                bank = 0
            cooldown = 0.35
            queue_redraw()

func _draw() -> void:
    block(0, 0, 960, 600, "101e32")
    label(42, 54, "LANTERN FEN CROSSING", 30, "fff0ba")
    label(559, 51, "LIGHTS    %d / 3" % mini(bank, 3), 17, "fee383")
    label(753, 51, "SPLASHES    %d" % splashes, 17, "9fd5cb")
    block(40, 82, 880, 450, "1a4251")
    for i in range(115):
        block(50 + (i * 107) % 821, 117 + (i * 71) % 364, 16 + (i % 3) * 6, 3, "2a5761")
    for y in [83, 465]:
        block(40, y, 880, 65, "2e6558")
    for i in range(5):
        var y := 495 - i * 95
        icon("willow" if i == 4 else "reeds", 92, y, 96)
        icon("reeds", 861, y, 82)
        var x := pad(i)
        if i == 0 or i == 4:
            block(412, y - 28, 136, 56, "aa8754")
            icon("lamps", 382, y, 65)
            icon("lamps", 578, y, 65)
        else:
            block(x - 68, y - 5, 136, 12, "77bc8f")
            for dx in [-44, 0, 44]:
                icon("lily", x + dx, y, 62)
            if i > bank:
                draw_circle(Vector2(x, y - 18), 18, Color("ffe894"))
                icon("firefly", x, y - 18, 45)
    if bank < 4:
        var ready := absf(pad(bank) - pad(bank + 1)) <= 68 and cooldown == 0
        var tint := Color("ffee9d" if ready else "a4d0e1")
        var landing := Vector2(pad(bank), 400 - bank * 95)
        draw_dashed_line(landing, landing + Vector2(0, 85), tint, 3, 6)
        draw_circle(landing, 25, tint, false, 3)
        label(148, 503, "JUMP!" if ready else "WAIT", 20, "ffefb5")
    icon("frog", pad(bank), 487 - bank * 95, 70)
    if bank == 4:
        block(255, 260, 450, 82, "101e32")
        label(313, 310, "THREE LIGHTS HOME", 29, "ffe894")
    label(42, 575, "Space / Up    Jump straight ahead when aligned             R    Restart", 19, "d5f6e4")

func verify() -> void:
    advance(1.1)
    press(KEY_UP)
    assert(bank == 0 and splashes == 1)
    press(KEY_R)
    press(KEY_SPACE)
    press(KEY_SPACE)
    assert(bank == 1 and splashes == 0)
    advance(0.65)
    await capture()
    for stage in [1, 2, 3]:
        for tick in range(900):
            if cooldown == 0 and absf(pad(bank) - pad(bank + 1)) <= 68:
                break
            advance(1.0 / 60.0)
        press(KEY_UP)
        assert(bank == stage + 1 and splashes == 0)
    press(KEY_SPACE)
    assert(bank == 4)
    press(KEY_R)
    assert(bank == 0 and elapsed == 0 and splashes == 0)
    finish()
