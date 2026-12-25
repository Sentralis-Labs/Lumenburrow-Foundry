# Silk Production Sprites · 0.1.0

<a name="loomvale--010"></a>

[Contact sheet](../showcase/loomvale-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/loomvale/loomvale-v0.1.0-showcase.png) · [Catalog](../catalog/loomvale.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Group the picker and basket at the mulberry tree. Use the swift, skeins and bolt stand as a second indoor scene. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/loomvale.py) uses integer drawing commands. The atlas is excluded from the inventory count.
