# Voxel Cliff Monastery · 0.1.0

[Contact sheet](../showcase/windvow-v0.1.0-contact-sheet.png) · [Demo](../previews/windvow/windvow-v0.1.0-preview.png) · [Catalog](../catalog/windvow.json) · [Recipe](../source/windvow.py)

## Foundry Voxel · Architecture and interiors

Snap three metre floor tiles at the same elevation. The path surface is 375 mm above the origin.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
