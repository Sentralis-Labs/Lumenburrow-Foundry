# Cinema Auditorium Seating · 0.1.0

<a name="staraisle--010"></a>

[Contact sheet](../showcase/staraisle-v0.1.0-contact-sheet.png) · [Demo](../previews/staraisle/staraisle-v0.1.0-preview.png) · [Catalog](../catalog/staraisle.json) · [Recipe](../source/staraisle.py)

The 4.473 by 2.516 m screen panel has a 16 to 9 aspect ratio. Place an original projection surface in front of it, slightly offset from the local front face to avoid overlap. The seat states are static.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
