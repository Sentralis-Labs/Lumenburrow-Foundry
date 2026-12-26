# Handling Equipment Control Sprites · 0.1.0

[Contact sheet](../showcase/liftpanel-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/liftpanel/liftpanel-v0.1.0-showcase.png) · [Catalog](../catalog/liftpanel.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The load animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/liftpanel.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Handling Equipment Control Sprites animation

[Frame capture](../previews/liftpanel/liftpanel-hoisting-v0.1.0-showcase.png) · [Animation](../portable/liftpanel/hoisting.png)

Slice hoisting.png into eight columns of 32 px. Loop at 8 fps in place of the still load, with the same ground anchor. Count the load once.
