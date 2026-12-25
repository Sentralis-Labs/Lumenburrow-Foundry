# River Fishing Sprites · 0.1.0

<a name="brookcast--010"></a>

[Contact sheet](../showcase/brookcast-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/brookcast/brookcast-v0.1.0-showcase.png) · [Catalog](../catalog/brookcast.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. The second row contains four static fish sprites. The silhouettes and color patterns are designed for overhead game scenes. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/brookcast.py) uses integer drawing commands. The atlas is excluded from the inventory count.
