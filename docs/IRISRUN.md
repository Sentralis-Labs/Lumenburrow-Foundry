# Canal Garden Footbridge · 0.1.0

<a name="irisrun--010"></a>

[Contact sheet](../showcase/irisrun-v0.1.0-contact-sheet.png) · [Demo](../previews/irisrun/irisrun-v0.1.0-preview.png) · [Catalog](../catalog/irisrun.json) · [Recipe](../source/irisrun.py)

The four metre bridge deck uses sixteen 25 cm segments. Connect landing centers 2.708 m either side. Collision uses steps up to 10.5 cm. Configure step handling in your controller. Hosted checks measure spans and proxy steps and sweep headroom at crest height. They do not simulate locomotion.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
