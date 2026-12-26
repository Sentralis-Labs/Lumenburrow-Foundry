# Courier Dressing Room Sprites · 0.1.0

[Contact sheet](../showcase/postrobe-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/postrobe/postrobe-v0.1.0-showcase.png) · [Catalog](../catalog/postrobe.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The cursor animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/postrobe.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Courier Dressing Room Sprites animation

[Frame capture](../previews/postrobe/postrobe-selecting-v0.1.0-showcase.png) · [Animation](../portable/postrobe/selecting.png)

Slice selecting.png into eight columns of 32 px. Loop at 8 fps in place of the still cursor, with the same ground anchor. Count the cursor once.

## Courier fitting room

[See both couriers](../previews/dressing/courier-fitting-v0.1.0-preview.png) · [Godot project](../engines/dressing) · [Character guide](COURIERS.md)

Open project.godot in the courier-fitting-v0.1.0 artifact with Godot 4.8 stable and run the scene. H changes the hat badge, P changes the parcel decoration and C clears both slots. The two couriers show adjacent choices. The matching dressing room sprites are available separately.

To assemble the demo from source, copy the couriers, postpin and giftwrap folders from portable into engines/dressing/models. The script attaches each accessory to the head or parcel joint with offsets specific to each character. It replaces the previous child when switching items. Use these offsets with the original hats and loads only. No new character models or animation clips are needed.
