# City Playground Equipment · 0.1.0

<a name="kitepark--010"></a>

[Contact sheet](../showcase/kitepark-v0.1.0-contact-sheet.png) · [Demo](../previews/kitepark/kitepark-v0.1.0-preview.png) · [Catalog](../catalog/kitepark.json) · [Recipe](../source/kitepark.py)

Use the models as static scenery. The swing seats, spring, ladder and chute are fixed. Proxy boxes support obstacle avoidance along the path between the play tower and swing frame. Interactive play would require separate physics and animation.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
