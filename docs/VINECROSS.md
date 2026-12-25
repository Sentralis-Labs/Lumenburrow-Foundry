# Rainforest Observation Platforms · 0.1.0

<a name="vinecross--010"></a>

[Contact sheet](../showcase/vinecross-v0.1.0-contact-sheet.png) · [Demo](../previews/vinecross/vinecross-v0.1.0-preview.png) · [Catalog](../catalog/vinecross.json) · [Recipe](../source/vinecross.py)

Offset the curved bypass 3.6 m along author X and 0.8 m along author Y from the platform. Top surfaces are 0.88 m high. The collision on the curved section uses twelve overlapping-width box segments. Keep movement near the centerline.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
