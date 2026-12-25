# Cliff Railway and Station · 0.1.0

<a name="deepfare--010"></a>

[Contact sheet](../showcase/deepfare-v0.1.0-contact-sheet.png) · [Demo](../previews/deepfare/deepfare-v0.1.0-preview.png) · [Catalog](../catalog/deepfare.json) · [Recipe](../source/deepfare.py)

Repeat track at 2.4 m. Place the cable at 0.276 m and the car at 0.35 m on the rails. The car and station use static blocking boxes. The display checks exterior clearance only.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
