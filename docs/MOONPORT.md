# Retro Lunar Freight Signals · 0.1.0

[Contact sheet](../showcase/moonport-v0.1.0-contact-sheet.png) · [Demo](../previews/moonport/moonport-v0.1.0-preview.png) · [Catalog](../catalog/moonport.json) · [Recipe](../source/moonport.py)

## Foundry Retro · Roads and transportation

Set the signal bases on the 0.18 m cargo deck. Align the portal to a 3 m bay and keep the stop board beside the lane. The gate proxy leaves 2.12 m across below a 2.15 m header. Place the operator controls at the lane boundary.

All lights, scanners, turn indications and gates represent fixed signal states in matte color. Supply your own controller to change the route.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
