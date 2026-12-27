# Voxel Ridge Route Markers · 0.1.0

[Contact sheet](../showcase/postridge-v0.1.0-contact-sheet.png) · [Demo](../previews/postridge/postridge-v0.1.0-preview.png) · [Catalog](../catalog/postridge.json) · [Recipe](../source/postridge.py)

## Foundry Voxel · Landscapes and trails

Snap the expedition markers to a 125 mm grid. All markings use stepped geometry. The direction arrows are visual cues only. The posts block the central column, leaving room under projecting signs.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
