# Brick Sewer Tunnels · 0.1.0

<a name="siltvault--010"></a>

[Contact sheet](../showcase/siltvault-v0.1.0-contact-sheet.png) · [Demo](../previews/siltvault/siltvault-v0.1.0-preview.png) · [Catalog](../catalog/siltvault.json) · [Recipe](../source/siltvault.py)

Snap the sections at 3 m intervals. Keep the right bank at 0.54 m clear and set the footbridge at 0.327 m. The ladder is static scenery and needs separate climbing logic.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
