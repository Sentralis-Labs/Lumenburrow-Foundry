# Realism Helmet Fitting Stations · 0.1.0

[Contact sheet](../showcase/helmrack-v0.1.0-contact-sheet.png) · [Demo](../previews/helmrack/helmrack-v0.1.0-preview.png) · [Catalog](../catalog/helmrack.json) · [Recipe](../source/helmrack.py)

## Foundry Realism · Architecture and interiors

Use 1.2 m spacing between modules. Set the mirror near a fitting counter and keep the floor clear around the storage carousel. Align the locker and drying frame against a wall. The visor trays, fitting block, strap fixture and gauge can sit on a counter by raising their base pivots.

Helmet shells, visors and straps use fixed geometry for outfitting room scenes. One simplified box represents each station. The models have no functional testing, protective rating or rig.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
