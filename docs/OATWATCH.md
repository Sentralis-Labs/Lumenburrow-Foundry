# Grain Mill and Sails · 0.1.0

<a name="oatwatch--010"></a>

[Contact sheet](../showcase/oatwatch-v0.1.0-contact-sheet.png) · [Demo](../previews/oatwatch/oatwatch-v0.1.0-preview.png) · [Catalog](../catalog/oatwatch.json) · [Recipe](../source/oatwatch.py)

The mill door is a facade. Place the drive cap 4.04 m above the tower base. The separate sail mesh has a ground pivot and its hub sits 2.4 m above that pivot. For rotation, parent it to a hub node at world elevation 4.8 m with a local vertical offset of −2.4 m on the mesh. The model is static. The hosted check measures the radial envelope and axle alignment.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
