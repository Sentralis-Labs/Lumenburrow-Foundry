# Underground Flood Controls · 0.1.0

<a name="drownwell--010"></a>

[Contact sheet](../showcase/drownwell-v0.1.0-contact-sheet.png) · [Demo](../previews/drownwell/drownwell-v0.1.0-preview.png) · [Catalog](../catalog/drownwell.json) · [Recipe](../source/drownwell.py)

The sluice is a blocked opening and the ladder needs a separate climbing controller. Red controls indicate interaction points for game code. The water is stylized geometry. The demonstrated dry route runs between the staff and lever housing.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
