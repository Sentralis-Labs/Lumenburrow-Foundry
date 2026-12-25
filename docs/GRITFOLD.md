# Stone Sheep Pens · 0.1.0

<a name="gritfold--010"></a>

[Contact sheet](../showcase/gritfold-v0.1.0-contact-sheet.png) · [Demo](../previews/gritfold/gritfold-v0.1.0-preview.png) · [Catalog](../catalog/gritfold.json) · [Recipe](../source/gritfold.py)

Use the central passage of the sorting race. Side dividers are fixed in the straight-through position. Leave the entrance and side exits clear of nearby stone walls.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.

The straight race has 0.926 m between the inner faces of the side colliders. The demonstration sweeps a 0.6 m diameter capsule along the center for 5.193 m. This checks the straight route only. The pen center sits 4.071 m to the left of the race origin to clear the diagonal exit.
