# Materials Recovery Depot · 0.1.0

[Contact sheet](../showcase/recovery-v0.1.0-contact-sheet.png) · [Demo](../previews/recovery/recovery-v0.1.0-preview.png) · [Catalog](../catalog/recovery.json) · [Recipe](../source/recovery.py)

## Classic · Industrial yard

The same cardboard bale fits both the scale and the cage. Center it on the scale at 0.164 m or in the cage at 0.2095 m. The open-front cage uses a solid obstacle proxy. The bale has no separate proxy. Keep a clear central lane between the press and handling gear. All parts are static. Use the fork as an attachment on a compatible vehicle.

[Public station](DROPOFF.md) · [Sorting sprites](SORTABLES.md)

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
