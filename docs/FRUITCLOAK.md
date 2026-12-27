# Orchard Wind and Wildlife Covers · 0.1.0

[Contact sheet](../showcase/fruitcloak-v0.1.0-contact-sheet.png) · [Demo](../previews/fruitcloak/fruitcloak-v0.1.0-preview.png) · [Catalog](../catalog/fruitcloak.json) · [Recipe](../source/fruitcloak.py)

## Foundry Classic · Farms and food production

Use a 3 m grid. The net tent and wire cloche enclose young plants. The display branch shows fruit bags, while the lower hanging skirt protects against browsing. The folding wind screen and reed shelter mark the exposed edge.

The pennants, kite and rotating mirrors have static poses. Put them away from the walk lane. The catalog treats these frames as obstacles, including the closed tent. The models have no simulated wind or animal behavior.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
