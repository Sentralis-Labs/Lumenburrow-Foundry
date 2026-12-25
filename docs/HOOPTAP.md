# Cooperage Sprites · 0.1.0

[Contact sheet](../showcase/hooptap-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/hooptap/hooptap-v0.1.0-showcase.png) · [Catalog](../catalog/hooptap.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The cooper seats the hoop over eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/hooptap.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Hoop mallet

[Frame capture](../previews/hooptap/hooptap-hammer-v0.1.0-showcase.png) · [Animation](../portable/hooptap/hammer.png)

Slice hammer.png into eight columns of 32 px. Loop at 8 fps in place of the still mallet, with the same ground anchor. Count the mallet once.
