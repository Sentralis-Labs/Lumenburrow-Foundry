# Beanstalk Growth Animations · 0.1.0

<a name="cloudbean--010"></a>

[Contact sheet](../showcase/cloudbean-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/cloudbean/cloudbean-v0.1.0-showcase.png) · [Catalog](../catalog/cloudbean.json)

Each row of the contact sheet is one plant. The CC0 pack contains four 128 × 32 transparent PNG strips and one 512 × 32 atlas. Each strip has four 32 × 32 cells in playback order. Play at 2 fps for two seconds, stopping on their final pose, with the ground pivot at (16,28). Count four plants. The atlas and additional poses do not increase the count.

For a centered AnimatedSprite2D use the following setup with one strip. Use nearest filtering, lossless import and no mipmaps.

```gdscript
func play_grow(actor: AnimatedSprite2D, strip: Texture2D) -> void:
    var bank = SpriteFrames.new()
    bank.add_animation(&"grow")
    bank.set_animation_loop(&"grow", false)
    bank.set_animation_speed(&"grow", 2.0)
    for i in range(4):
        var tile = AtlasTexture.new()
        tile.atlas = strip
        tile.region = Rect2(32*i, 0, 32, 32)
        tile.filter_clip = true
        bank.add_frame(&"grow", tile)
    actor.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    actor.offset = Vector2(0,-12)
    actor.sprite_frames = bank
    actor.play(&"grow")
```

The [Godot fixture](../engines/godot2d/cloudbean.gd) plays all four sequences to completion from the shared atlas and checks the strip pixels against each imported frame. The [source](../source/cloudbean.py) checks the ground baseline and requires distinct poses. For turn-based growth, set the frame directly to 0, 1, 2 or 3 after pausing. Frame 3 holds the final stage.
