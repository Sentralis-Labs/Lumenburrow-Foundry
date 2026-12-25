# Monorail Passenger Cars · 0.1.0

<a name="loopliner--010"></a>

[Contact sheet](../showcase/loopliner-v0.1.0-contact-sheet.png) · [Demo](../previews/loopliner/loopliner-v0.1.0-preview.png) · [Catalog](../catalog/loopliner.json) · [Recipe](../source/loopliner.py)

For a static display on Skygirder straight beams, place vehicle bases at 5.36 m and the gangway at 6.406 m. Disable overlapping static collision when combining. Curved travel and animation are outside the demo.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
