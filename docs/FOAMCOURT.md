# Dolphin Fountain Plaza · 0.1.0

<a name="foamcourt--010"></a>

[Contact sheet](../showcase/foamcourt-v0.1.0-contact-sheet.png) · [Demo](../previews/foamcourt/foamcourt-v0.1.0-preview.png) · [Catalog](../catalog/foamcourt.json) · [Recipe](../source/foamcourt.py)

Walk through the pergola toward the fountain. The water streams are static, and the drain is a surface detail with no collision. The fountain proxy covers the basin.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
