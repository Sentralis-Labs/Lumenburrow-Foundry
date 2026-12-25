# Steel Fire Escape Modules · 0.1.0

<a name="ironzig--010"></a>

[Contact sheet](../showcase/ironzig-v0.1.0-contact-sheet.png) · [Demo](../previews/ironzig/ironzig-v0.1.0-preview.png) · [Catalog](../catalog/ironzig.json) · [Recipe](../source/ironzig.py)

Build a 3 m story with two 1.5 m flights facing opposite directions. Each flight has eight 0.1875 m steps. The capsule test checks the return landing. Supply stair stepping in the character controller. For game scenery only.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
