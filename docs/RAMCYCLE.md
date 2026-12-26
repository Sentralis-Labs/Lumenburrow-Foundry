# Reclamation Yard Sprites · 0.1.0

[Contact sheet](../showcase/ramcycle-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/ramcycle/ramcycle-v0.1.0-showcase.png) · [Catalog](../catalog/ramcycle.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. The press animation uses eight frames. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/ramcycle.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Foundry Pixel · Reclamation Yard Sprites animation

[Frame capture](../previews/ramcycle/ramcycle-pressing-v0.1.0-showcase.png) · [Animation](../portable/ramcycle/pressing.png)

Slice pressing.png into eight columns of 32 px. Loop at 8 fps in place of the still press, with the same ground anchor. Count the press once.

## Reclamation press

[Preview](../previews/reclamation/reclamation-press-v0.1.0-preview.png) · [Interactive Godot project](../engines/reclamation)

Run the reclamation-press-v0.1.0 artifact in Godot 4.8 stable. Press Space to cycle the press, N for the next appliance and R to reload. For a source checkout, copy the ramworks and junkbin directories from portable into engines/reclamation/models.

The ram moves between fixed stops. Its moving plate and the static bed have collision. At contact the solid appliance gives way to decorative pieces that clear two seconds after the return stroke. This scripted effect uses consecutive groups of twelve triangles from the original box exports. Preserve their ordering when rebuilding. The fragments have no physics bodies. Only the press and appliance are interactive.
