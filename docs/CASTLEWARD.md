# Overworld Map Icons · 0.1.0

<a name="castleward--010"></a>

[Contact sheet](../showcase/castleward-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/castleward/castleward-v0.1.0-showcase.png) · [Catalog](../catalog/castleward.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. These landmarks use a fixed center anchor for map placement. The river and path details are internal to each marker. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/castleward.py) uses integer drawing commands. The atlas is excluded from the inventory count.
