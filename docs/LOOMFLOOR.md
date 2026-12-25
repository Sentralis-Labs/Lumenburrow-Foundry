# Workshop Floor and Rug Tiles · 0.1.0

<a name="loomfloor--010"></a>

[Contact sheet](../showcase/loomfloor-v0.1.0-contact-sheet.png) · [Godot floor demo](../previews/loomfloor/loomfloor-v0.1.0-showcase.png) · [Catalog](../catalog/loomfloor.json) · [Recipe](../source/loomfloor.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Arrange the first nine columns as a 3 × 3 rug in reading order. Repeat edges to extend the rug. Use column 9 as a plain woven center around the medallion in column 4. Columns 10–15 are planks, joinery, threshold, grating, cellar door and shavings. Lay them against the outer edges of the rugs or each other.

The [Godot fixture](../engines/godot2d/loomfloor.gd) compares all 196 compatible edge pairs and assembles four workshop bays. The demonstration and atlas are excluded from the asset count.
