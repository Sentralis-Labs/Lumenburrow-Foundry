# Pedestrian Signal Equipment · 0.1.0

[Contact sheet](../showcase/walklight-v0.1.0-contact-sheet.png) · [Demo](../previews/walklight/walklight-v0.1.0-preview.png) · [Catalog](../catalog/walklight.json) · [Recipe](../source/walklight.py)

## Foundry Classic · Crosswalk signals

The [crossing](CURBLOOP.md) layout places three post bases at 0.3595 m on the curb grate tops, the keep-left sign at 0.426 m on the island and the barrier and cabinet at 0.20 m. All displays are static. Add timing, audio and request logic in the receiving game. See also [City Crossing Tiles](CITYJOIN.md).

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
