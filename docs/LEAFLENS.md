# Treetop Research Sprites · 0.1.0

[Contact sheet](../showcase/leaflens-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/leaflens/leaflens-v0.1.0-showcase.png) · [Catalog](../catalog/leaflens.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The binoculars animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/leaflens.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Treetop Research Sprites animation

[Frame capture](../previews/leaflens/leaflens-scan-v0.1.0-showcase.png) · [Animation](../portable/leaflens/scan.png)

Slice scan.png into eight columns of 32 px. Loop at 8 fps in place of the still binoculars, with the same ground anchor. Count the binoculars once.
