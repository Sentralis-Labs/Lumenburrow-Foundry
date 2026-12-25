# Dungeon Light Animations · 0.1.0

<a name="duskflare--010"></a>

[Contact sheet](../showcase/duskflare-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/duskflare/duskflare-v0.1.0-showcase.png) · [Catalog](../catalog/duskflare.json)

Each row of the contact sheet is one fixture. The CC0 pack contains four 128 × 32 transparent PNG strips and one 512 × 32 atlas. Each strip has four 32 × 32 cells in playback order. Play at 8 fps on a half-second loop with the ground pivot at (16,28). Count four fixtures. The atlas and additional poses do not increase the count.

For a centered AnimatedSprite2D use the following setup with one strip. Use nearest filtering, lossless import and no mipmaps.

```gdscript
func play_flicker(actor: AnimatedSprite2D, strip: Texture2D) -> void:
    var bank = SpriteFrames.new()
    bank.add_animation(&"flicker")
    bank.set_animation_loop(&"flicker", true)
    bank.set_animation_speed(&"flicker", 8.0)
    for i in range(4):
        var tile = AtlasTexture.new()
        tile.atlas = strip
        tile.region = Rect2(32*i, 0, 32, 32)
        tile.filter_clip = true
        bank.add_frame(&"flicker", tile)
    actor.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
    actor.offset = Vector2(0,-12)
    actor.sprite_frames = bank
    actor.play(&"flicker")
```

The [Godot fixture](../engines/godot2d/duskflare.gd) plays all four loops from the shared atlas and checks the strip pixels against each imported frame. The [source](../source/duskflare.py) checks the ground baseline and requires distinct poses. These are painted sprites. Add a separate Light2D if you need illumination.
