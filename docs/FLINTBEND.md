# Hillside Flagstone Stairs · 0.1.0

<a name="flintbend--010"></a>

[Contact sheet](../showcase/flintbend-v0.1.0-contact-sheet.png) · [Demo](../previews/flintbend/flintbend-v0.1.0-preview.png) · [Catalog](../catalog/flintbend.json) · [Recipe](../source/flintbend.py)

The 2 m ramp and stair climb 0.60 m between 0.20 and 0.80 m landings. Use the listed boxes in order. The ramp has ten 6 cm collision steps and the stair has five 12 cm risers. Configure step assist in your controller. Godot samples support at 240 points and sweeps a raised capsule between adjacent samples. This measures clearance and support. Character locomotion depends on your controller.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
