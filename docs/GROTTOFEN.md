# Cave Pool Edge Tiles · 0.1.0

<a name="grottofen--010"></a>

[Contact sheet](../showcase/grottofen-v0.1.0-contact-sheet.png) · [Godot cave pool demo](../previews/grottofen/grottofen-v0.1.0-showcase.png) · [Catalog](../catalog/grottofen.json) · [Recipe](../source/grottofen.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Mark each vertex as water (0) or land (1). Number the corners clockwise from the top left. Select a zero-based atlas column with `NW + 2*NE + 4*SE + 8*SW`. Share both vertices on each common edge. Column 0 is deep water and 15 is dry stone. Columns 5 and 10 handle diagonal rock corners. To make an isolated pool, set one vertex inside dry land to water.

The [Godot fixture](../engines/godot2d/grottofen.gd) compares every compatible edge on the imported atlas, covering 64 horizontal and 64 vertical joins. It checks native and enlarged pixels before assembling the 25 × 6 demonstration map. Neither the atlas nor the example map adds to inventory.
