# Geothermal Mineral Surface Tiles · 0.1.0

<a name="calcirock--010"></a>

[Contact sheet](../showcase/calcirock-v0.1.0-contact-sheet.png) · [Godot travertine demo](../previews/calcirock/calcirock-v0.1.0-showcase.png) · [Catalog](../catalog/calcirock.json) · [Recipe](../source/calcirock.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Repeat a single travertine pattern to cover a surface or mix any two along their shared edge. The map below the native and enlarged views shows three repeats per direction for each motif. These procedurally drawn pixel textures supply color only.

The [Godot fixture](../engines/pixel/calcirock/calcirock.gd) compares every compatible edge on the imported atlas, covering 256 horizontal and 256 vertical joins. It checks native and enlarged pixels before assembling the 25 × 6 demonstration map. Neither the atlas nor the example map adds to inventory.
