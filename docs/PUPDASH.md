# Dog Agility Course · 0.1.0

[Contact sheet](../showcase/pupdash-v0.1.0-contact-sheet.png) · [Demo](../previews/pupdash/pupdash-v0.1.0-preview.png) · [Catalog](../catalog/pupdash.json) · [Recipe](../source/pupdash.py)

## Foundry Classic · Training lanes

The tunnel and tire are open for a 290 × 304 mm test envelope. Center it at 186 mm above ground for the tunnel or 724 mm for the tire. A full-size character can walk beside the tunnel. Complete the course with the [trial station](TRIALTENT.md).

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
