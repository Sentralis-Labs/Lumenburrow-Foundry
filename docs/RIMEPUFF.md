# Winter Weather Animations · 0.1.0

<a name="rimepuff--010"></a>

[Contact sheet](../showcase/rimepuff-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/rimepuff/rimepuff-v0.1.0-showcase.png) · [Catalog](../catalog/rimepuff.json)

Each row of the contact sheet is one effect. The CC0 pack contains four 128 × 32 transparent PNG strips and one 512 × 32 atlas. Each strip has four 32 × 32 cells in playback order. Play at 8 fps on a half-second loop with the ground pivot at (16,28). Count four effects. The atlas and additional poses do not increase the count.

For a centered AnimatedSprite2D use the following setup with one strip. Use nearest filtering, lossless import and no mipmaps.

```gdscript
func play_weather(actor: AnimatedSprite2D, strip: Texture2D) -> void:
    var bank = SpriteFrames.new()
    bank.add_animation(&"weather")
    bank.set_animation_loop(&"weather", true)
    bank.set_animation_speed(&"weather", 8.0)
    for i in range(4):
        var tile = AtlasTexture.new()
        tile.atlas = strip
        tile.region = Rect2(32*i, 0, 32, 32)
        tile.filter_clip = true
        bank.add_frame(&"weather", tile)
    actor.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    actor.offset = Vector2(0,-12)
    actor.sprite_frames = bank
    actor.play(&"weather")
```

The [Godot fixture](../engines/pixel/rimepuff/rimepuff.gd) plays all four loops from the shared atlas and checks the strip pixels against each imported frame. The [source](../source/rimepuff.py) checks the ground baseline and requires distinct poses. Place the chimney and wind vane at the roofline and the powder at ground level.
