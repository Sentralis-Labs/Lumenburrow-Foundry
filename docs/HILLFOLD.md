# Earth and Fieldstone Terrain · 0.1.0

<a name="hillfold--010"></a>

[Contact sheet](../showcase/hillfold-v0.1.0-contact-sheet.png) · [Demo](../previews/hillfold/hillfold-v0.1.0-preview.png) · [Catalog](../catalog/hillfold.json) · [Recipe](../source/hillfold.py)

Use 2 m placement increments with an elevation change of 0.8 m. The ramp uses 16 box increments of 5 cm. The steps use five risers of 16 cm. The hosted test measures the run, landing seams and heights, then sweeps a Godot capsule across the upper level. This does not simulate a particular controller climbing stairs. Configure step handling in your game.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
