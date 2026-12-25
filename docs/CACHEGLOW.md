# Treasure Reveal Animations · 0.1.0

<a name="cacheglow--010"></a>

[Contact sheet](../showcase/cacheglow-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/cacheglow/cacheglow-v0.1.0-showcase.png) · [Catalog](../catalog/cacheglow.json)

Each row of the contact sheet is one reward. The CC0 pack contains four 128 × 32 transparent PNG strips and one 512 × 32 atlas. Each strip has four 32 × 32 cells in playback order. Play at 2 fps for two seconds, stopping on the exposed reward, with the ground pivot at (16,28). Count four rewards. The atlas and additional poses do not increase the count.

For a centered AnimatedSprite2D use the following setup with one strip. Use nearest filtering, lossless import and no mipmaps.

```gdscript
func play_reveal(actor: AnimatedSprite2D, strip: Texture2D) -> void:
    var bank = SpriteFrames.new()
    bank.add_animation(&"reveal")
    bank.set_animation_loop(&"reveal", false)
    bank.set_animation_speed(&"reveal", 2.0)
    for i in range(4):
        var tile = AtlasTexture.new()
        tile.atlas = strip
        tile.region = Rect2(32*i, 0, 32, 32)
        tile.filter_clip = true
        bank.add_frame(&"reveal", tile)
    actor.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    actor.offset = Vector2(0,-12)
    actor.sprite_frames = bank
    actor.play(&"reveal")
```

The [Godot fixture](../engines/godot2d/cacheglow.gd) plays all four sequences to completion from the shared atlas and checks the strip pixels against each imported frame. The [source](../source/cacheglow.py) checks the ground baseline and requires distinct poses. For turn-based reveals, set the frame directly to 0, 1, 2 or 3 after pausing. Frame 3 represents the exposed reward.
