# Kiln Workshop Sprites · 0.1.0

<a name="emberling--010"></a>

[Contact sheet](../showcase/emberling-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/emberling/emberling-v0.1.0-showcase.png) · [Catalog](../catalog/emberling.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the body sprites with the fixtures at a common foot line. The small tools use the same 32 pixel cell. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/emberling.py) uses integer drawing commands. The atlas is excluded from the inventory count.
