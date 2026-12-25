# Dungeon Interaction Icons · 0.1.0

<a name="deepvault--010"></a>

[Contact sheet](../showcase/deepvault-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/deepvault/deepvault-v0.1.0-showcase.png) · [Catalog](../catalog/deepvault.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use for dungeon map events. Each glyph represents a distinct fixture. Assign collisions and state changes in the consuming game. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/deepvault.py) uses integer drawing commands. The atlas is excluded from the inventory count.
