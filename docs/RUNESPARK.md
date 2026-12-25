# Rune Archive Sprites · 0.1.0

[Contact sheet](../showcase/runespark-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/runespark/runespark-v0.1.0-showcase.png) · [Catalog](../catalog/runespark.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. Match the green Eye, gold Arrow and coral Trident to the [Voxel archive](RUNEHALL.md) by shape. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/runespark.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Awakening the Eye

[Frame capture](../previews/runespark/runespark-shine-v0.1.0-showcase.png) · [Animation](../portable/runespark/shine.png)

Slice shine.png into eight columns of 32 px. Loop at 8 fps in place of the still Eye, with the same ground anchor. Count the Eye once.
