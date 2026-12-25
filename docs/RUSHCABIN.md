# Canal Narrowboat Exterior · 0.1.0

<a name="rushcabin--010"></a>

[Contact sheet](../showcase/rushcabin-v0.1.0-contact-sheet.png) · [Demo](../previews/rushcabin/rushcabin-v0.1.0-preview.png) · [Catalog](../catalog/rushcabin.json) · [Recipe](../source/rushcabin.py)

Deck is at 1.3 m above hull base. Set cabin base there and skylight at 3.6015 m. Gangway base at 1.1095 m. Static model with no buoyancy simulation.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
