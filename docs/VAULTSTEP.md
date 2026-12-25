# Parkour Obstacles · 0.1.0

<a name="vaultstep--010"></a>

[Contact sheet](../showcase/vaultstep-v0.1.0-contact-sheet.png) · [Demo](../previews/vaultstep/vaultstep-v0.1.0-preview.png) · [Catalog](../catalog/vaultstep.json) · [Recipe](../source/vaultstep.py)

The bars allow standing passage. The low tunnel needs a crouching controller. The curved bank uses six stepped volumes for blocking.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
