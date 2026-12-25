# Stained Glass Workshop Sprites · 0.1.0

<a name="leadvine--010"></a>

[Contact sheet](../showcase/leadvine-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/leadvine/leadvine-v0.1.0-showcase.png) · [Catalog](../catalog/leadvine.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The four arched motifs match the rose, bell, comet and fish in Prismcourt. Keep the individual tools and the bench on separate layers. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/leadvine.py) uses integer drawing commands. The atlas is excluded from the inventory count.
