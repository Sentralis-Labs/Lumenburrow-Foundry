# Mine Pumping and Settling Equipment · 0.1.0

[Contact sheet](../showcase/sumptrain-v0.1.0-contact-sheet.png) · [Demo](../previews/sumptrain/sumptrain-v0.1.0-preview.png) · [Catalog](../catalog/sumptrain.json) · [Recipe](../source/sumptrain.py)

## Foundry Classic · Caves and mining

Build the pump train from left to right with the caged suction foot, paired priming cylinders, volute pump and cyclone. Align floor pivots at 2 m intervals on X. The 372 mm square flanges meet at local X = ±1 m with their centers 0.56 m above the floor.

Place the slurry mixer, inclined settling plates, circular scraper and filter press separately along the opposite side of the aisle. The demo keeps the center path clear at Z = 0. These are static game props for a fictional mine. Moving parts, fluid simulation and interactions require separate game logic.

Use the original CC0-1.0 GLBs with +Y up and vertex colors. Create static collision boxes from the local center and full size in meters. Convert the recipe’s X, depth and elevation to (X, elevation, −depth), then apply yaw in degrees about +Y.

Hosted checks compare the corners of each flange. Blender 5.3.0 renders the collection. Godot 4.8 stable checks imports, proxy centers and a 0.6 m wide capsule path. Roblox Studio compatibility is untested.
