# Dry Forest Grasses and Sedges · 0.1.0

[Contact sheet](../showcase/ochregrass-v0.1.0-contact-sheet.png) · [Demo](../previews/ochregrass/ochregrass-v0.1.0-preview.png) · [Catalog](../catalog/ochregrass.json) · [Recipe](../source/ochregrass.py)

## Foundry Classic · Plants and gardens

Place the tall plume, drooping reed and ladder spike behind the lower hummock and creeping fans. The demo spaces plants 1.86 m apart. Rotate the wind-swept grass together to show a prevailing wind, then vary the angles of the three-headed crown sedge and shorter nut clubs along the path.

Each plant is one connected, static ground-cover mesh of at most 300 triangles. All eight are decorative with no collision. The hosted aisle check covers plant geometry as well as the Godot capsule path.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports and the central aisle. No Roblox Studio test is claimed.
