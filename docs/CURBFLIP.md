# Street Food Festival Sprites · 0.1.0

[Contact sheet](../showcase/curbflip-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/curbflip/curbflip-v0.1.0-showcase.png) · [Catalog](../catalog/curbflip.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The pan animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/curbflip.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Street Food Festival Sprites animation

[Frame capture](../previews/curbflip/curbflip-flipping-v0.1.0-showcase.png) · [Animation](../portable/curbflip/flipping.png)

Slice flipping.png into eight columns of 32 px. Loop at 8 fps in place of the still pan, with the same ground anchor. Count the pan once.
