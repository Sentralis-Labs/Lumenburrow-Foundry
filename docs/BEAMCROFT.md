# Medieval Townhouse Loft · 0.1.0

<a name="beamcroft--010"></a>

[Contact sheet](../showcase/beamcroft-v0.1.0-contact-sheet.png) · [Demo](../previews/beamcroft/beamcroft-v0.1.0-preview.png) · [Catalog](../catalog/beamcroft.json) · [Recipe](../source/beamcroft.py)

Repeat the floor and roof half every 3.2 m. Place the roof piece at .759 m above the floor base and rotate a second copy 180 degrees to enclose the loft. The hatch opening requires a separate climbing controller.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
