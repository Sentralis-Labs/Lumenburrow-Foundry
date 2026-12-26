# Seaplane Pontoon Tiles · 0.1.0

<a name="piersign--010"></a>

[Contact sheet](../showcase/piersign-v0.1.0-contact-sheet.png) · [Godot pontoon demo](../previews/piersign/piersign-v0.1.0-showcase.png) · [Catalog](../catalog/piersign.json) · [Recipe](../source/piersign.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Connect the midpoints of cardinal edges. Select a zero-based column with `north + 2*east + 4*south + 8*west`, where each exit is 1 for a pontoon and 0 for lake. Adjacent tiles must agree about the exit on their shared edge. Column 0 is lake infill, 5 goes north to south, 10 runs east to west and 15 connects all four directions.

The [Godot fixture](../engines/pixel/piersign/piersign.gd) compares every compatible edge on the imported atlas, covering 128 horizontal and 128 vertical joins. It checks native and enlarged pixels before assembling the 25 × 6 demonstration map. Neither the atlas nor the example map adds to inventory.
