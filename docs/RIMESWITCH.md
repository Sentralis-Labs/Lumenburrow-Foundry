# Snowy Mountain Trail · 0.1.0

<a name="rimeswitch--010"></a>

[Contact sheet](../showcase/rimeswitch-v0.1.0-contact-sheet.png) · [Demo](../previews/rimeswitch/rimeswitch-v0.1.0-preview.png) · [Catalog](../catalog/rimeswitch.json) · [Recipe](../source/rimeswitch.py)

Approach from author −Y on the left flight. Turn right across the 0.942 m landing and climb back toward −Y to 1.884 m. Each step rises 0.157 m. Godot tests the turn and geometry checks cover the rises. Configure your character controller for the steps. Add rail blockers for gameplay.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
