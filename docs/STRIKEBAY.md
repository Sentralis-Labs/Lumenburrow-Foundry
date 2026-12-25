# Bowling Alley Modules · 0.1.0

<a name="strikebay--010"></a>

[Contact sheet](../showcase/strikebay-v0.1.0-contact-sheet.png) · [Demo](../previews/strikebay/strikebay-v0.1.0-preview.png) · [Catalog](../catalog/strikebay.json) · [Recipe](../source/strikebay.py)

Align the three lane modules on 4 m centers along X. Repeat the middle lane for a longer run. Surface height is 0.20 m. Pins, balls and score displays are static dressing without bowling logic or individual collision.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
