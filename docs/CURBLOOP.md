# Modular City Crosswalks · 0.1.0

[Contact sheet](../showcase/curbloop-v0.1.0-contact-sheet.png) · [Demo](../previews/curbloop/curbloop-v0.1.0-preview.png) · [Catalog](../catalog/curbloop.json) · [Recipe](../source/curbloop.py)

## Foundry Classic · Modular crossing

Snap the 4 × 4 m bays to a 4 m grid. Align the 0.20 m walking surface with [cycle lane modules](MINTWAY.md). Lay the approach, striped lane, refuge, second lane and opposite approach along the depth axis. The [signal props](WALKLIGHT.md) use the refuge as layout origin. The markings and dimensions are for game scenes.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
