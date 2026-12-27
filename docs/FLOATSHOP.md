# Floating Repair Workshops · 0.1.0

[Contact sheet](../showcase/floatshop-v0.1.0-contact-sheet.png) · [Demo](../previews/floatshop/floatshop-v0.1.0-preview.png) · [Catalog](../catalog/floatshop.json) · [Recipe](../source/floatshop.py)

## Foundry Classic · Waterways and seafaring

Place the covered repair bay between the chain winch and the anvil. Arrange the hose reel, spar bench, pipe bender, spares drawers and sawing station in service order along a parallel dock.

Use a water surface 0.32 m above the underside pivot and place modules at 4 m intervals along X. Their maximum depth is 3 m. End faces meet at a 1.4 m wide path 0.80 m above the pivot. The demo checks this path with a Godot capsule.

These are stationary repair floats. Boxes cover the walking strip and fixed equipment. Keep the outboard edges off player routes. Moving vessels, buoyancy, operating tools and safety systems require game logic.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
