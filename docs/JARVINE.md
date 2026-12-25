# Vegetable Preserving Sprites · 0.1.0

<a name="jarvine--010"></a>

[Contact sheet](../showcase/jarvine-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/jarvine/jarvine-v0.1.0-showcase.png) · [Catalog](../catalog/jarvine.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the trellis, arbor and harvest basket outdoors. Set the crock and jar shelf alongside the washing bench. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/jarvine.py) uses integer drawing commands. The atlas is excluded from the inventory count.
