extends Node2D
const ART := ["skate", "ribbon", "boards", "star"]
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

const RINK := [
    "#########",
    "#.......#",
    "#...#.#.#",
    "#.#.....#",
    "#.#.....#",
    "#......##",
    "#########",
]
const RIBBONS := [Vector2i(7,2), Vector2i(4,4), Vector2i(3,5), Vector2i(6,3)]
const LIMIT := 8
const TILE := 62
var skater := Vector2i.ONE
var ribbons: Array = []
var history: Array = []
var trail: Array[Vector2i] = []

func reset() -> void:
    skater = Vector2i.ONE
    ribbons = RIBBONS.duplicate()
    history.clear()
    trail.clear()
    queue_redraw()

func slide(direction: Vector2i) -> void:
    if ribbons.is_empty() or history.size() == LIMIT:
        return
    var next := skater + direction
    if RINK[next.y][next.x] == "#":
        return
    history.append([skater, ribbons.duplicate(), trail.duplicate()])
    trail.assign([skater])
    while RINK[next.y][next.x] != "#":
        skater = next
        ribbons.erase(skater)
        trail.append(skater)
        next += direction
    queue_redraw()

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    match (event as InputEventKey).keycode:
        KEY_LEFT, KEY_A: slide(Vector2i.LEFT)
        KEY_RIGHT, KEY_D: slide(Vector2i.RIGHT)
        KEY_UP, KEY_W: slide(Vector2i.UP)
        KEY_DOWN, KEY_S: slide(Vector2i.DOWN)
        KEY_R: reset()
        KEY_Z:
            if history.size() > 0:
                var old: Array = history.pop_back()
                skater = old[0]
                ribbons = old[1]
                trail.assign(old[2])
                queue_redraw()

func _draw() -> void:
    block(0, 0, 960, 600, "17213c")
    label(56, 62, "RINK RIBBON PUZZLE", 33, "ecfaff")
    for y in range(RINK.size()):
        for x in range(RINK[y].length()):
            var at := Vector2i(x,y)
            var px := 87 + TILE * x
            var py := 124 + TILE * y
            var wall: bool = RINK[y][x] == "#"
            block(px - 30, py - 30, 60, 60, "344770" if wall else "b5e4f3")
            if wall:
                icon("boards", px, py, 48)
            if at in trail:
                draw_circle(Vector2(px, py), 6, Color("3996bb"))
            if at in ribbons:
                draw_circle(Vector2(px, py), 27, Color("fff3e8"))
                icon("ribbon", px, py, 54)
            if at == skater:
                draw_circle(Vector2(px, py), 28, Color("29519b"))
                icon("skate", px, py, 56)
    label(666, 146, "RIBBONS", 18, "9cdcec")
    for i in range(4):
        draw_circle(Vector2(685 + i * 53, 191), 22, Color("344770"))
        if i < 4 - ribbons.size():
            icon("star", 685 + i * 53, 191, 44)
    label(666, 272, "SLIDES LEFT", 18, "9cdcec")
    label(664, 330, "%02d" % (LIMIT - history.size()), 50, "ffde92")
    var hint := "Slide to a barrier."
    if ribbons.is_empty():
        hint = "ALL COLLECTED!"
    elif history.size() == LIMIT:
        hint = "OUT OF SLIDES"
    label(666, 421, hint, 22, "fff3e8")
    label(666, 457, "Z   Undo slide", 18, "9cdcec")
    label(666, 488, "R   Restart", 18, "9cdcec")
    label(56, 568, "Arrows or WASD    /    Collect all four ribbons in eight slides.", 19, "c5e8fa")

func verify() -> void:
    press(KEY_UP)
    assert(history.is_empty())
    press(KEY_D)
    press(KEY_S)
    assert(skater == Vector2i(7,4) and ribbons.size() == 3)
    await capture()
    press(KEY_Z)
    assert(skater == Vector2i(7,1) and ribbons.size() == 4)
    for key in [KEY_DOWN, KEY_LEFT, KEY_DOWN, KEY_RIGHT, KEY_UP]:
        press(key)
    assert(ribbons.is_empty() and history.size() == 6)
    press(KEY_LEFT)
    assert(history.size() == 6)
    press(KEY_R)
    for i in range(4):
        press(KEY_RIGHT)
        press(KEY_LEFT)
    press(KEY_DOWN)
    assert(skater == Vector2i.ONE and history.size() == LIMIT and ribbons.size() == 4)
    press(KEY_R)
    assert(history.is_empty() and trail.is_empty())
    finish()
