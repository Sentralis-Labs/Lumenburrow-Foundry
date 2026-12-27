# Feed Preparation and Transfer · 0.1.0

[Contact sheet](../showcase/feedfloor-v0.1.0-contact-sheet.png) · [Demo](../previews/feedfloor/feedfloor-v0.1.0-preview.png) · [Catalog](../catalog/feedfloor.json) · [Recipe](../source/feedfloor.py)

## Foundry Classic · Farms and food production

The flaking rolls, steaming drum and pellet plate represent different processing stations. Use the water measure and portion gate between storage and the loading area. The tipping sack cradle, bucket rail and feed barrow illustrate transfer at three scales.

Keep the center lane clear on a 3 m grid. Use the box proxies as static obstacles. A moving bucket, opening flap or rolling barrow needs its own game controls and collision updates.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
