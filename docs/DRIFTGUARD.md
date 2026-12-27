# Snow Drift Barriers and Slope Retention · 0.1.0

[Contact sheet](../showcase/driftguard-v0.1.0-contact-sheet.png) · [Demo](../previews/driftguard/driftguard-v0.1.0-preview.png) · [Catalog](../catalog/driftguard.json) · [Recipe](../source/driftguard.py)

## Foundry Classic · Landscapes and trails

Use a 3 m grid. Repeat the raised slats and terraced sills along X at that pitch. Each spans the full bay and has a matching proxy width. Keep the trestle and comb uphill from the central trail. Use the radial tripod near turns.

The angled vanes, rudder and fixed scoop mark the direction of the wind in this fictional snow scene. No wind, snow or slope simulation runs in the meshes. Treat the terraces as blocked terrain.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
