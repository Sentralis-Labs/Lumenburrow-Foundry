# Fishing Wharf and Boat · 0.1.0

<a name="brinehook--010"></a>

[Contact sheet](../showcase/brinehook-v0.1.0-contact-sheet.png) · [Demo](../previews/brinehook/brinehook-v0.1.0-preview.png) · [Catalog](../catalog/brinehook.json) · [Recipe](../source/brinehook.py)

Snap pier sections on a 2 m grid. Match a shore at 0.90 m elevation along the demo’s author Y −2 m boundary. Set the dinghy origin at (1.8, 0, 0.178) in author coordinates to reach the mooring post. The line is part of the stationary boat. The hosted test checks the endpoint against a placed post. Place net racks and counters away from the approach.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
