# Gothic Civic Clockwork · 0.1.0

[Contact sheet](../showcase/tollroom-v0.1.0-contact-sheet.png) · [Demo](../previews/tollroom/tollroom-v0.1.0-preview.png) · [Catalog](../catalog/tollroom.json) · [Recipe](../source/tollroom.py)

## Foundry Gothic · Architecture and interiors

Use 3 m centers and set the pivots on a tower floor, 0.16 m above a gallery base. Align the large hand shafts and gear assembly behind the hour dial. Place the strike mechanism, chained weights and bell rack in the upper chamber. The covered pendulum and winding stand occupy the lower chamber.

The mechanisms use stationary poses and one simplified box each. Hands and wheels have no timekeeping logic. The bells are silent.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
