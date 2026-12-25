# Skatepark Ramps and Obstacles · 0.1.0

<a name="skatebolt--010"></a>

[Contact sheet](../showcase/skatebolt-v0.1.0-contact-sheet.png) · [Demo](../previews/skatebolt/skatebolt-v0.1.0-preview.png) · [Catalog](../catalog/skatebolt.json) · [Recipe](../source/skatebolt.py)

Use the level aisle for pedestrian traffic. The quarter pipe, pyramid, fun box and kicker use stepped boxes approximating the ramp profiles. For rolling contact build a smooth gameplay collider from the recipe profile. Wheel physics and tricks are outside the static demo.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
