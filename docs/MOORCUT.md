# Peat Banks and Trench Crossing · 0.1.0

<a name="moorcut--010"></a>

[Contact sheet](../showcase/moorcut-v0.1.0-contact-sheet.png) · [Demo](../previews/moorcut/moorcut-v0.1.0-preview.png) · [Catalog](../catalog/moorcut.json) · [Recipe](../source/moorcut.py)

## Crossing the drain

Align the face, run, planks, roots and end at 2 m intervals along X. The trench spans 0.86 m across Z. Keep the water surface at 0.1485 m. The end closes the positive X side. Use the drying field inland.

The plank proxy is 1.132 m wide with a top at 0.554 m. Match the approach to this height. The Godot capsule checks clearance along Z at deck height. Stepping up, swimming and water flow require game logic.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
