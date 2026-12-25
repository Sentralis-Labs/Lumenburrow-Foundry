# River Shrine Puzzle · 0.1.0

<a name="eelward--010"></a>

[Contact sheet](../showcase/eelward-v0.1.0-contact-sheet.png) · [Demo](../previews/eelward/eelward-v0.1.0-preview.png) · [Catalog](../catalog/eelward.json) · [Recipe](../source/eelward.py)

Place the beacon at the waterline. Gate is open, shell empty and handle forward. These static states need gameplay logic to react to the tide.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
