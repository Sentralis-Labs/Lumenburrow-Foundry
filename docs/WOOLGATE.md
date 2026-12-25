# Upland Sheepfold Gate and Gear · 0.1.0

<a name="woolgate--010"></a>

[Contact sheet](../showcase/woolgate-v0.1.0-contact-sheet.png) · [Demo](../previews/woolgate/woolgate-v0.1.0-preview.png) · [Catalog](../catalog/woolgate.json) · [Recipe](../source/woolgate.py)

The gate uses a pivot on the hinge post. Rotate about local Godot Y for opening and closing. The example holds it open at 90 degrees. Only the open pose has a tested 1.46 m lane. The gate and hurdle are independent pieces.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
