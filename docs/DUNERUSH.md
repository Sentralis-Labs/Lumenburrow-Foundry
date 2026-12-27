# Dune Grasses and Runners · 0.1.0

[Contact sheet](../showcase/dunerush-v0.1.0-contact-sheet.png) · [Demo](../previews/dunerush/dunerush-v0.1.0-preview.png) · [Catalog](../catalog/dunerush.json) · [Recipe](../source/dunerush.py)

## Foundry Classic · Plants and gardens

Set out sea oats and sea couch grass at the dune crest. Plant marram and sand curl grass on sheltered faces. Keep the radial and zigzag runners close to the sand so the low connectors sit on the surface. The review scene spaces plants 1.86 m apart.

Each plant is one connected, static ground-cover mesh of at most 300 triangles. All eight are decorative with no collision. The hosted aisle check covers plant geometry as well as the Godot capsule path.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports and the central aisle. No Roblox Studio test is claimed.
