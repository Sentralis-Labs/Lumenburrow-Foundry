# Modern Public Aquarium · 0.1.0

[Contact sheet](../showcase/reefhall-v0.1.0-contact-sheet.png) · [Demo](../previews/reefhall/reefhall-v0.1.0-preview.png) · [Catalog](../catalog/reefhall.json) · [Recipe](../source/reefhall.py)

## Foundry Classic · Architecture and interiors

Open-front cutaway exhibits. Centre a static fish at local X and Z zero, origin 0.98 m above the tank base. Disable fish collision for display inside the solid tank proxy.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
