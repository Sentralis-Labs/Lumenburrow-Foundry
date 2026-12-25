# Ice Cave Crossing · 0.1.0

<a name="driftice--010"></a>

[Contact sheet](../showcase/driftice-v0.1.0-contact-sheet.png) · [Demo](../previews/driftice/driftice-v0.1.0-preview.png) · [Catalog](../catalog/driftice.json) · [Recipe](../source/driftice.py)

Set approach terrain to the height of the bridge deck at 0.541 m. The demo shows a separate arch on the lower level. Two Godot sweeps check the bridge at height and the lower portal from ground level. No automated descent between these elevations is assumed.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
