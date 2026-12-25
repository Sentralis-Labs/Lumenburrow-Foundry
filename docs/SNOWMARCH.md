# Antarctic Expedition Sprites · 0.1.0

[Contact sheet](../showcase/snowmarch-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/snowmarch/snowmarch-v0.1.0-showcase.png) · [Catalog](../catalog/snowmarch.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The penguin alternates its steps over eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/snowmarch.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Penguin gait

[Frame capture](../previews/snowmarch/snowmarch-step-v0.1.0-showcase.png) · [Animation](../portable/snowmarch/step.png)

Slice step.png into eight columns of 32 px. Loop at 8 fps in place of the still penguin, with the same ground anchor. Count the penguin once.
