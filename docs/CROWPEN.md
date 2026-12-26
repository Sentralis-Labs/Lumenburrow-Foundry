# Ink Raven Heraldry Sprites · 0.1.0

[Contact sheet](../showcase/crowpen-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/crowpen/crowpen-v0.1.0-showcase.png) · [Catalog](../catalog/crowpen.json)

Preserve the ivory hatch marks and red seal accents with integer scaling. Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The wing animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/crowpen.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Ink · Ink Raven Heraldry Sprites animation

[Frame capture](../previews/crowpen/crowpen-unfold-v0.1.0-showcase.png) · [Animation](../portable/crowpen/unfold.png)

Slice unfold.png into eight columns of 32 px. Loop at 8 fps in place of the still wing, with the same ground anchor. Count the wing once.
