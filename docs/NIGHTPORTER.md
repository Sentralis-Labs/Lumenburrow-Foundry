# Night Train Porter Sprites · 0.1.0

[Contact sheet](../showcase/nightporter-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/nightporter/nightporter-v0.1.0-showcase.png) · [Catalog](../catalog/nightporter.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The porter gives a departure signal. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/nightporter.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Departure signal

[Frame capture](../previews/nightporter/nightporter-salute-v0.1.0-showcase.png) · [Animation](../portable/nightporter/salute.png)

Slice salute.png into eight columns of 32 px. Loop at 4 fps in place of the still porter, with the same ground anchor. Count the porter once.
