# Riverbank Stepping Stones · 0.1.0

<a name="rushford--010"></a>

[Contact sheet](../showcase/rushford-v0.1.0-contact-sheet.png) · [Demo](../previews/rushford/rushford-v0.1.0-preview.png) · [Catalog](../catalog/rushford.json) · [Recipe](../source/rushford.py)

Join the path tiles on a 3 m grid. The ford has five rows of stones at 12 cm. The incline starts at the same elevation and rises 5.8 cm for each subsequent plank. Keep the gate on the fork with its base on the path. The Godot capsule passes through the gate. The seams and incline boxes are checked separately.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
