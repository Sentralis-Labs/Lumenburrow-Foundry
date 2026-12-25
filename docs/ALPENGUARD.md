# Alpine Rescue Icons · 0.1.0

<a name="alpenguard--010"></a>

[Contact sheet](../showcase/alpenguard-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/alpenguard/alpenguard-v0.1.0-showcase.png) · [Catalog](../catalog/alpenguard.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use centered regions at 32 px and integer multiples with nearest sampling. Signal orange distinguishes rescue gear from cool metal on dark and pale panels. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/alpenguard.py) uses integer drawing commands. The atlas is excluded from the inventory count.
