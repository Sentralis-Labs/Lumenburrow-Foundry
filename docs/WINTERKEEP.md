# Winter Survival Icons · 0.1.0

<a name="winterkeep--010"></a>

[Contact sheet](../showcase/winterkeep-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/winterkeep/winterkeep-v0.1.0-showcase.png) · [Catalog](../catalog/winterkeep.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. The four groups cover clothing, snow travel, camp equipment and rescue supplies. The recipe compares every finished atlas region to the matching file before Godot repeats the comparison after import. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/winterkeep.py) uses integer drawing commands. The atlas is excluded from the inventory count.
