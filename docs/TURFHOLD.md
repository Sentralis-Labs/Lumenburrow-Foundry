# Peat Harvest Yard · 0.1.0

<a name="turfhold--010"></a>

[Contact sheet](../showcase/turfhold-v0.1.0-contact-sheet.png) · [Demo](../previews/turfhold/turfhold-v0.1.0-preview.png) · [Catalog](../catalog/turfhold.json) · [Recipe](../source/turfhold.py)

## Loading the barrow

Seat the creel at the barrow origin with a 0.462 m vertical offset and matching yaw. The fixture checks the deck height and clearance inside both rails. The wheel and load are static. Add movement in the game if needed.

Use the shelter as exterior scenery. Its full box blocks the doorway. The hand spade and empty creel have no automatic collision.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
