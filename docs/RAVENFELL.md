# Fortress Gatehouse Defenses · 0.1.0

<a name="ravenfell--010"></a>

[Contact sheet](../showcase/ravenfell-v0.1.0-contact-sheet.png) · [Demo](../previews/ravenfell/ravenfell-v0.1.0-preview.png) · [Catalog](../catalog/ravenfell.json) · [Recipe](../source/ravenfell.py)

Set the gate’s author depth to −0.509 m. Use 2.351 m elevation when open and 0 m when closed. The included gate is a separate static mesh for animation by the consuming game. The hosted check compares the collision volume with the full travel channel. Godot checks the open approach. Snap the parapet at elevation 3 m over the 2 m arrow loop wall.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
