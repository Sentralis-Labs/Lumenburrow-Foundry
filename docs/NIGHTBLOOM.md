# Enchanted Forest Floor Icons · 0.1.0

<a name="nightbloom--010"></a>

[Contact sheet](../showcase/nightbloom-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/nightbloom/nightbloom-v0.1.0-showcase.png) · [Catalog](../catalog/nightbloom.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. The four groups are fungi, flowers, ground cover and seed heads. For placement against a ground line, use the bottom of the moss mound at pixel 29 in each cell. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/nightbloom.py) uses integer drawing commands. The atlas is excluded from the inventory count.
