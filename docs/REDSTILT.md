# Cozy Nordic Fishing Cabins · 0.1.0

[Contact sheet](../showcase/redstilt-v0.1.0-contact-sheet.png) · [Demo](../previews/redstilt/redstilt-v0.1.0-preview.png) · [Catalog](../catalog/redstilt.json) · [Recipe](../source/redstilt.py)

## Foundry Cozy · Architecture and interiors

Snap 3 m bays along the waterfront. Start walls at the 0.9 m deck height and seat the green roof at 3.5 m. Point the stairs away from the quay. Keep the water below the decking.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
