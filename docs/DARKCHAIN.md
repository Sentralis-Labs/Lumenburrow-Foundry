# Dungeon Machinery Sprites · 0.1.0

<a name="darkchain--010"></a>

[Contact sheet](../showcase/darkchain-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/darkchain/darkchain-v0.1.0-showcase.png) · [Catalog](../catalog/darkchain.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the first four cells for movement and hauling, the next eight for obstacles and controls, and the last four for the mirror, bellows, turret and ladder. These are static poses. Add interaction zones in the game. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/darkchain.py) uses integer drawing commands. The atlas is excluded from the inventory count.
