# Town Paving and Curbs · 0.1.0

<a name="roundsett--010"></a>

[Contact sheet](../showcase/roundsett-v0.1.0-contact-sheet.png) · [Demo](../previews/roundsett/roundsett-v0.1.0-preview.png) · [Catalog](../catalog/roundsett.json) · [Recipe](../source/roundsett.py)

Snap centers to a 2 m grid. The cobbles meet at a common 20 cm surface elevation. The corner and gutter use simplified flat proxies. The wall follows the curve with eight additional collision boxes. Allow 6.6 cm between the crossing and medallion proxies.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
