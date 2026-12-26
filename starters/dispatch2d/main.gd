extends Node2D
## Move the courier one square at a time. Push all three cargo pods onto docks.
const MAP := [
    "###########",
    "#...#.....#",
    "#.........#",
    "#..#...#..#",
    "#.........#",
    "#.....#...#",
    "###########",
]
const DOCKS := [Vector2i(1,2), Vector2i(5,1), Vector2i(9,4)]
const ORIGIN := Vector2(183,120)
const STEP := 54
var ship := Vector2i(5,4)
var cargo: Array[Vector2i] = []
var history: Array = []
var images := {}

func _ready() -> void:
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for item in ["courier","freight","collar","windows","planet"]:
        images[item] = load("res://art/" + item + ".png")
    reset()
    if "--verify" in OS.get_cmdline_user_args():
        verify.call_deferred()

func reset() -> void:
    ship = Vector2i(5,4)
    cargo.assign([Vector2i(3,2),Vector2i(5,3),Vector2i(7,4)])
    history.clear()
    queue_redraw()

func filled() -> int:
    var total := 0
    for pad in DOCKS:
        if pad in cargo:
            total += 1
    return total

func move(step: Vector2i) -> void:
    var target := ship + step
    if filled() == 3 or MAP[target.y][target.x] == "#":
        return
    var index := cargo.find(target)
    var beyond := target + step
    if index >= 0 and (MAP[beyond.y][beyond.x] == "#" or beyond in cargo):
        return
    history.append([ship, cargo.duplicate()])
    if index >= 0:
        cargo[index] = beyond
    ship = target
    queue_redraw()

func _unhandled_key_input(event: InputEvent) -> void:
    if not event.is_pressed() or event.is_echo():
        return
    match (event as InputEventKey).keycode:
        KEY_LEFT, KEY_A: move(Vector2i.LEFT)
        KEY_RIGHT, KEY_D: move(Vector2i.RIGHT)
        KEY_UP, KEY_W: move(Vector2i.UP)
        KEY_DOWN, KEY_S: move(Vector2i.DOWN)
        KEY_R: reset()
        KEY_Z:
            if not history.is_empty():
                var previous = history.pop_back()
                ship = previous[0]
                cargo.assign(previous[1])
                queue_redraw()

func label(at: Vector2, value: String, size: int, color: String) -> void:
    draw_string(ThemeDB.fallback_font,at,value,HORIZONTAL_ALIGNMENT_LEFT,-1,size,Color(color))

func icon(item: String, at: Vector2, size: int) -> void:
    draw_texture_rect(images[item],Rect2(at,Vector2(size,size)),false)

func _draw() -> void:
    draw_rect(Rect2(0,0,960,600),Color("100e24"))
    for i in range(155):
        draw_rect(Rect2((i*113)%960,(i*i*31+23)%600,2,2),Color("49426e"))
    icon("planet",Vector2(26,38),106)
    label(Vector2(178,55),"ORBITAL DISPATCH",36,"fff4dc")
    label(Vector2(181,88),"Push the three cargo pods onto the gold docks.",19,"acb2ea")
    label(Vector2(646,55),"BAY  01",28,"49e0ec")
    draw_rect(Rect2(173,110,614,398),Color("312858"))
    for y in range(MAP.size()):
        for x in range(MAP[y].length()):
            var cell := Vector2i(x,y)
            var at := ORIGIN + Vector2(cell)*STEP
            var wall: bool = MAP[y][x] == "#"
            draw_rect(Rect2(at,Vector2(52,52)),Color("423973" if wall else "181831"))
            if wall:
                icon("windows",at+Vector2(6,6),40)
            if cell in DOCKS:
                draw_rect(Rect2(at+Vector2(1,1),Vector2(50,50)),Color("3cded5" if cell in cargo else "ffbe50"),false,4)
                if cell not in cargo:
                    icon("collar",at+Vector2(5,5),42)
            if cell in cargo:
                icon("freight",at+Vector2(2,2),48)
            if cell==ship:
                icon("courier",at+Vector2(2,2),48)
    label(Vector2(810,188),"DOCKED",15,"acb2ea")
    label(Vector2(810,234),"%d / 3" % filled(),34,"ffc867")
    label(Vector2(810,295),"MOVES",15,"acb2ea")
    label(Vector2(810,335),str(history.size()),32,"49e0ec")
    label(Vector2(181,550),"WASD or arrows     Move          Z     Undo          R     Restart",18,"fff4dc")
    if filled()==3:
        draw_rect(Rect2(252,259,456,98),Color("15102e"))
        label(Vector2(304,301),"ALL CARGO DOCKED",29,"55eeee")
        label(Vector2(357,333),"Press R to play again",19,"fff4dc")

func press(key: Key) -> void:
    var event := InputEventKey.new()
    event.keycode = key
    event.pressed = true
    _unhandled_key_input(event)

func verify() -> void:
    await RenderingServer.frame_post_draw
    assert(get_viewport().get_texture().get_image().save_png("res://review.png")==OK)
    press(KEY_UP)
    press(KEY_Z)
    assert(history.is_empty() and ship==Vector2i(5,4))
    press(KEY_W)
    press(KEY_W)
    press(KEY_W)
    assert(history.size()==2 and filled()==1)
    for key in [KEY_LEFT,KEY_LEFT,KEY_LEFT,KEY_DOWN,KEY_DOWN,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT,KEY_RIGHT]:
        press(key)
    assert(filled()==3)
    var last := ship
    press(KEY_LEFT)
    assert(ship==last)
    press(KEY_R)
    assert(filled()==0 and history.is_empty())
    print("DISPATCH PLAYTHROUGH OK")
    get_tree().quit()
