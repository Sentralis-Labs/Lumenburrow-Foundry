# Rain Garden Sprites · 0.1.0

<a name="rainpocket--010"></a>

[Contact sheet](../showcase/rainpocket-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/rainpocket/rainpocket-v0.1.0-showcase.png) · [Catalog](../catalog/rainpocket.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. Pair the curb, grille and culvert with Runlet. The gauge, worker and raised walk complement Sedgeway. These are decorative illustrations with a common anchor, not terrain tiles. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/rainpocket.py) uses integer drawing commands. The atlas is excluded from the inventory count.
