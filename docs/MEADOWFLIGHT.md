# Flying Animal Animations · 0.1.0

<a name="meadowflight--010"></a>

[Sheet](../showcase/meadowflight-v0.1.0-contact-sheet.png) · [Godot frame capture](../previews/meadowflight/meadowflight-v0.1.0-showcase.png) · [Catalog](../catalog/meadowflight.json)

Four sprite strips, each 128 × 32, share a 16,16 pivot per 32 px frame. The atlas rows contain butterfly, bee, dragonfly and swallow in that order. The butterfly and dragonfly face up. The bee and swallow face right. Move each actor independently of its looping wing cycle.

Use lossless import with nearest filtering in Godot 4.8. In AnimatedSprite2D split the strip into four frames horizontally. Enable looping. Set butterfly to 8 fps, bee to 12, dragonfly to 14 and swallow to 9. The [hosted demo](../engines/godot2d/flight.gd) compares imported regions, checks each actor emits a loop signal and captures all four phases at integer scale. The four subjects count once each regardless of frame count.
