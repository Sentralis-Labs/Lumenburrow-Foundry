# Hillside Kite Festival · 0.1.0

[Contact sheet](../showcase/skyfair-v0.1.0-contact-sheet.png) · [Demo](../previews/skyfair/skyfair-v0.1.0-preview.png) · [Catalog](../catalog/skyfair.json) · [Recipe](../source/skyfair.py)

## Foundry Classic · Flight display

These six rigid sails have separate silhouettes, thin cloth panels and a two-leg bridle each. Add your own line to the gold knot. Its local Godot position in meters is (0, height, 0.359) except on the lantern, where Z is 0.698. Heights are 0.788 for the diamond, 0.674 for the ray, 0.821 for the lantern, 0.798 for the swallow, 0.770 for the wheel and 0.783 for the crest.

The cutaway shows staged flight elevations. The props have no physics or wind simulation. Pair them with the [workshop](WINDSHOP.md) and [windsock](HILLWIND.md).

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
