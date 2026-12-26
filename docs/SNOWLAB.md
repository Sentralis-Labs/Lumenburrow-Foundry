# Realism Alpine Weather Station Modules · 0.1.0

[Contact sheet](../showcase/snowlab-v0.1.0-contact-sheet.png) · [Demo](../previews/snowlab/snowlab-v0.1.0-preview.png) · [Catalog](../catalog/snowlab.json) · [Recipe](../source/snowlab.py)

## Foundry Realism · Architecture and interiors

Snap at 3 m intervals along X. The instrument bay, insulated wall and observation window close a weather station. The doorway preserves a 1.4 m opening. Mount the roof above the wall tops at 3 m. Exterior panels and the doorway use solid collision boxes.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
