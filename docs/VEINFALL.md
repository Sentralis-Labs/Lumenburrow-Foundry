# Mineral Cave Formations · 0.1.0

<a name="veinfall--010"></a>

[Contact sheet](../showcase/veinfall-v0.1.0-contact-sheet.png) · [Demo](../previews/veinfall/veinfall-v0.1.0-preview.png) · [Catalog](../catalog/veinfall.json) · [Recipe](../source/veinfall.py)

The sequence in `turns` follows the passage from the ironstone band toward the quartz. Godot tests each of the four adjoining segments against the same static boxes. The salt terraces are decorative obstacles.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
