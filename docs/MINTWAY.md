# Protected Cycle Lane Modules · 0.1.0

<a name="mintway--010"></a>

[Contact sheet](../showcase/mintway-v0.1.0-contact-sheet.png) · [Demo](../previews/mintway/mintway-v0.1.0-preview.png) · [Catalog](../catalog/mintway.json) · [Recipe](../source/mintway.py)

Join at 4 m centers along X, with deck at 0.20 m. Rotate 90 degrees at the junction to add a side route. The raised crossing uses five low steps. Hosted checks measure 2 m clear width and test overhead and side clearance with a horizontal capsule sweep, without simulating bicycle suspension.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
