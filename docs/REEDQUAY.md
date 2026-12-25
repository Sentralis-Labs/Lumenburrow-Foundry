# Marsh Cargo Landing · 0.1.0

<a name="reedquay--010"></a>

[Contact sheet](../showcase/reedquay-v0.1.0-contact-sheet.png) · [Demo](../previews/reedquay/reedquay-v0.1.0-preview.png) · [Catalog](../catalog/reedquay.json) · [Recipe](../source/reedquay.py)

Set the ramp origin 5.2 m along negative author Y from the junction. The deck meets Rushfen at 1.2 m. Collision approximates the incline with 20 steps of 6 cm. Use a step-capable controller or supply a slope collider. Godot sweeps the upper deck only. The seam check samples the plank edges.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
