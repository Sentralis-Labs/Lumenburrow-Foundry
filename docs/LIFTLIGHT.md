# Office Tower Sprites · 0.1.0

[Contact sheet](../showcase/liftlight-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/liftlight/liftlight-v0.1.0-showcase.png) · [Catalog](../catalog/liftlight.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The lift animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/liftlight.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Office Tower Sprites animation

[Frame capture](../previews/liftlight/liftlight-arrival-v0.1.0-showcase.png) · [Animation](../portable/liftlight/arrival.png)

Slice arrival.png into eight columns of 32 px. Loop at 8 fps in place of the still lift, with the same ground anchor. Count the lift once.
