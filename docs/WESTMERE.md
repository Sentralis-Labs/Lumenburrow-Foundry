# Windmill Tower and Machinery · 0.1.0

<a name="westmere--010"></a>

[Contact sheet](../showcase/westmere-v0.1.0-contact-sheet.png) · [Demo](../previews/westmere/westmere-v0.1.0-preview.png) · [Catalog](../catalog/westmere.json) · [Recipe](../source/westmere.py)

In Godot mount the sails under a pivot 5.714 m above the tower base and 2.178 m out toward the entrance. Offset the child mesh by (0, −3.56, 0). Rotate its parent about local Z. The floor-mounted gear’s axle is along local X at 0.722 m. The demo is static. The capsule sweep checks the entry with the rotor in its starting position. Reserve the full rotor arc when animating.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
