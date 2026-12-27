# Courtyard Drains and Rain Chains · 0.1.0

[Contact sheet](../showcase/gutterstone-v0.1.0-contact-sheet.png) · [Demo](../previews/gutterstone/gutterstone-v0.1.0-preview.png) · [Catalog](../catalog/gutterstone.json) · [Recipe](../source/gutterstone.py)

## Classic · Architecture and interiors

Connect the open and grated channels at 2 m intervals with 384 mm wide ends and a 94 mm bed height. Join the elbow at the right end of a straight segment to turn toward negative Z in Godot. The source sockets_m table identifies center contacts. The chains and barrel are scenery with no water simulation.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
