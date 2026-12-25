# Palace Floor Tiles · 0.1.0

<a name="stonecourt--010"></a>

[Contact sheet](../showcase/stonecourt-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/stonecourt/stonecourt-v0.1.0-showcase.png) · [Catalog](../catalog/stonecourt.json)

Use the 16 opaque 32 px floor tiles individually or as one 512 × 32 atlas. The four groups cover foundation tiles, borders, medallions and inlays. Each edge has a matching one-pixel grout line. Set the TileSet grid to 32 × 32 pixels with no separation. Rotate corners in the editor. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/stonecourt.py) uses integer drawing commands. The atlas is excluded from the inventory count.
