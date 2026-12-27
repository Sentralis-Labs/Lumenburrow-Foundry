extends Node2D

var art := {}
var result := ""

func prepare(slugs: String) -> void:
    texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    for slug in slugs.split(" "):
        art[slug] = load("res://art/" + slug + ".png")
    if "--verify" in OS.get_cmdline_user_args():
        call_deferred("verify")

func icon(slug: String, x: float, y: float, side: float) -> void:
    draw_texture_rect(art[slug], Rect2(x-side/2, y-side/2, side, side), false)

func panel(x: float, y: float, w: float, h: float, shade: String) -> void:
    draw_rect(Rect2(x,y,w,h), Color(shade))

func caption(x: float, y: float, value: String, size: int, shade: String = "fff5da") -> void:
    draw_string(ThemeDB.fallback_font, Vector2(x-400,y), value, HORIZONTAL_ALIGNMENT_CENTER, 800, size, Color(shade))

func footer(text: String) -> void:
    panel(0,533,960,67,"101421")
    caption(480,574,text + "      /      R  Restart",18)
    if result:
        panel(0,121,960,409,"131828de")
        caption(480,312,result,38)
        caption(480,365,"R    Play again",20,"fec875")

func press(key: Key) -> void:
    var event := InputEventKey.new()
    event.pressed = true
    event.keycode = key
    call("_unhandled_key_input", event)

func capture() -> void:
    queue_redraw()
    await RenderingServer.frame_post_draw
    var error := get_viewport().get_texture().get_image().save_png("res://review.png")
    assert(error == OK)

func finish() -> void:
    print("CRAFT PLAYTHROUGH OK ", ProjectSettings.get_setting("application/config/name"))
    get_tree().quit()
