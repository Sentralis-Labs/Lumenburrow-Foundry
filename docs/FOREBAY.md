# Underground Settling Chambers · 0.1.0

[Contact sheet](../showcase/forebay-v0.1.0-contact-sheet.png) · [Demo](../previews/forebay/forebay-v0.1.0-preview.png) · [Catalog](../catalog/forebay.json) · [Recipe](../source/forebay.py)

## Classic · Caves and mining

Snap the two-metre beds end to end along local Y in the source. Keep the cascade upstream. Treat each settling screen as a solid obstacle and route players around the water. The rafts and rake are static.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
