# Alpine Terrain Tiles · 0.1.0

<a name="frostpass--alpine-trail--010"></a>

[Sheet](../showcase/frostpass-v0.1.0-contact-sheet.png) · [Demo](../previews/frostpass/frostpass-v0.1.0-showcase.png) · [Catalog](../catalog/frostpass.json)

Set up a lossless 256 × 32 atlas with eight 32 px cells, nearest sampling and no mipmaps. Give each grid vertex one value, 1 for snow or 0 for exposed slate. Read the four corners clockwise from northwest and choose the catalog cell whose corners match after a clockwise quarter turn. Keep the fir and cairn upright on solid snow and solid slate respectively.

The six ground masks cover all sixteen configurations with rotations. The landmarks are two additional original tiles. The [recipe](../source/frostpass.py) checks every internal edge pixel in the example and emits an eight-column map of atlas indices and clockwise turn counts. Godot 4.8 compares the rotated map to a nearest-neighbor reference at 4×. No player collision is assigned.
