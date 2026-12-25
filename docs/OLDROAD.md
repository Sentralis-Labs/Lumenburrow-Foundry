# Meadow Path Tiles · 0.1.0

<a name="oldroad--meadow-paths--010"></a>

[Contact sheet](../showcase/oldroad-v0.1.0-contact-sheet.png) · [Godot route](../previews/oldroad/oldroad-v0.1.0-showcase.png) · [Catalog](../catalog/oldroad.json)

Create a Godot 4.8 TileSet with a 32 × 32 grid and the 256 × 32 atlas. Use nearest filtering, no mipmaps, lossless compression and no margin or cell spacing. The pond is decorative. Add collision for water separately if desired.

Read ports clockwise from north. The unrotated track and stone steps connect north to south. Bend connects north to east. Fork connects west, north and east. Crossing has all four ports and turnout ends the path from the north. Meadow and pond have grass edges. Rotate in quarter turns around the center. Rotations and the combined atlas are excluded from the count.

The [source](../source/oldroad.py) defines a demo with 48 placements. The hosted run checks pixel continuity on matching sides, compares each imported atlas region with its source, then compares the rotated Godot scene against a 4× nearest reference. The review artifact includes map.json as row-major pairs of atlas index and clockwise quarter turns.
