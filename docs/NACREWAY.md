# Marble and Sand Tiles · 0.1.0

<a name="nacreway--010"></a>

[Contact sheet](../showcase/nacreway-v0.1.0-contact-sheet.png) · [Godot sunken court demo](../previews/nacreway/nacreway-v0.1.0-showcase.png) · [Catalog](../catalog/nacreway.json) · [Recipe](../source/nacreway.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Mark each vertex as sand (0) or marble (1). Number the corners clockwise from the top left. Select a zero-based atlas column with `NW + 2*NE + 4*SE + 8*SW`. Share both vertices on each common edge. Column 0 is shell sand and 15 is inlaid marble. Columns 5 and 10 handle diagonal marble corners. To make a sandy patch, set a single vertex inside a marble floor to sand.

The [Godot fixture](../engines/godot2d/nacreway.gd) compares every compatible edge on the imported atlas, covering 64 horizontal and 64 vertical joins. It checks native and enlarged pixels before assembling the 25 × 6 demonstration map. Neither the atlas nor the example map adds to inventory.
