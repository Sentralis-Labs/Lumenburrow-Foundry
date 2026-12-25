# Sun Dial Tomb Puzzle · 0.1.0

<a name="flarelock--010"></a>

[Contact sheet](../showcase/flarelock-v0.1.0-contact-sheet.png) · [Demo](../previews/flarelock/flarelock-v0.1.0-preview.png) · [Catalog](../catalog/flarelock.json) · [Recipe](../source/flarelock.py)

The grate fits the Dayvault gate when centered. Add an Area3D over the tile to trigger gameplay. Move the gate and its proxy together. Rotate the whole dial around local Y or separate the rings in the source for independent motion. No effects or simulation are included.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
