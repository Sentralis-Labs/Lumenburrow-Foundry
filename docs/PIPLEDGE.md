# Stone Orchard Terraces · 0.1.0

<a name="pipledge--010"></a>

[Contact sheet](../showcase/pipledge-v0.1.0-contact-sheet.png) · [Demo](../previews/pipledge/pipledge-v0.1.0-preview.png) · [Catalog](../catalog/pipledge.json) · [Recipe](../source/pipledge.py)

Connect the corner, wall and end bay at elevation 0.9 m. Fit either the 1.8 m stair run or 3 m incline along a 2 m open edge. The ramp collision approximates the slope in 18 steps of 5 cm. For wheels use a continuous sloping collider in your engine. The hosted capsule crosses the upper platform. It does not test controller movement up the slope.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
