# Walkable Utility Galleries · 0.1.0

[Contact sheet](../showcase/ductwalk-v0.1.0-contact-sheet.png) · [Demo](../previews/ductwalk/ductwalk-v0.1.0-preview.png) · [Catalog](../catalog/ductwalk.json) · [Recipe](../source/ductwalk.py)

## Foundry Classic · Public services and utilities

Snap along X in 4 m increments with the walkway at 0.16 m. Each end has a central 1.5 m wide passage with 2.30 m of headroom. The open bay accepts fixtures centered 1.36 m to either side of the centerline. The water main axis sits 0.84 m above the walking surface.

Use the open bay and service rack for equipment. The other sections carry paired mains, heat return headers, inspection lights, overhead cables, suspended conduits or expansion joints. Blue marks water and red marks heat. Collision reserves each side for service equipment. The demo checks the central route in Godot. Geometry checks cover both ends of each module. These are static game structures.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
