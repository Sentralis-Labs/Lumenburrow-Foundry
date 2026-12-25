# Metro Station Furniture · 0.1.0

<a name="northline--010"></a>

[Contact sheet](../showcase/northline-v0.1.0-contact-sheet.png) · [Demo](../previews/northline/northline-v0.1.0-preview.png) · [Catalog](../catalog/northline.json) · [Recipe](../source/northline.py)

The gates are fixed in the open pose with 1.086 m between inner proxy faces. The demo checks a 0.60 m capsule through this opening. Place the top escalator landing at 1.60 m. The stairs have ten stationary 0.16 m risers. Add a character controller or escalator animation in the consuming project.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
