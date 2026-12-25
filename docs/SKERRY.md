# Coastal Cliff Habitats · 0.1.0

<a name="skerry--010"></a>

[Contact sheet](../showcase/skerry-v0.1.0-contact-sheet.png) · [Demo](../previews/skerry/skerry-v0.1.0-preview.png) · [Catalog](../catalog/skerry.json) · [Recipe](../source/skerry.py)

The pine uses a narrow trunk collider. Kelp and barnacles are nonblocking. Repeated fronds in the demo count once. The tide pool uses a shallow solid proxy and an opaque water surface. Keep the central dry passage clear. The ledge and stack use simplified blocking volumes.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
