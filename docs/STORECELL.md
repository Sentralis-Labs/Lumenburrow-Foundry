# Winter Pantry Icons · 0.1.0

<a name="storecell--010"></a>

[Contact sheet](../showcase/storecell-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/storecell/storecell-v0.1.0-showcase.png) · [Catalog](../catalog/storecell.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the centered 32 px regions at integer scale with nearest filtering. The light rims and shaded edges distinguish pantry goods on warm inventory panels. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/storecell.py) uses integer drawing commands. The atlas is excluded from the inventory count.
