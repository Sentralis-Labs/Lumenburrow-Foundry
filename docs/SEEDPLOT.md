# Garden Prop Sprites · 0.1.0

<a name="seedplot--010"></a>

[Contact sheet](../showcase/seedplot-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/seedplot/seedplot-v0.1.0-showcase.png) · [Catalog](../catalog/seedplot.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use a shared (16, 28) pixel ground pivot. On a centered Sprite2D set offset to Vector2(0, -12) to place the ground point at the node origin. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/seedplot.py) uses integer drawing commands. The atlas is excluded from the inventory count.
