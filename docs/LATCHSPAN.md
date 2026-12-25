# Castle Drawbridge Machinery · 0.1.0

<a name="latchspan--010"></a>

[Contact sheet](../showcase/latchspan-v0.1.0-contact-sheet.png) · [Demo](../previews/latchspan/latchspan-v0.1.0-preview.png) · [Catalog](../catalog/latchspan.json) · [Recipe](../source/latchspan.py)

The lowered oak leaf has a ground pivot. Add a hinge parent .193 m above the leaf base at the rear edge, with local X as the rotation axis. The demo tests the lowered crossing at 2.21 m above the masonry base. The chain pair and arms are fixed. Supply animation, chain deformation and moving collision before lifting.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
