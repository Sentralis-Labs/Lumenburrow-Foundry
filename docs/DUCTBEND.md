# Utility Gallery Bends and Access · 0.1.0

[Contact sheet](../showcase/ductbend-v0.1.0-contact-sheet.png) · [Demo](../previews/ductbend/ductbend-v0.1.0-preview.png) · [Catalog](../catalog/ductbend.json) · [Recipe](../source/ductbend.py)

## Foundry Classic · Public services and utilities

Use a 4 m square grid and a floor level of 0.16 m. Rotate each module around its center in 90° steps. Recipe ports use east for +X, west for −X, north for author +Y (−Z after export), and south for author −Y. The central 1.5 m lanes have 2.30 m of headroom.

The elbow and sweeping corner turn south from the east. The fork adds a south exit to the through route. The crossing opens all four sides. The sliding gate, crawlway above the lane and inspection recess keep the east and west exits. The ladder terminates a south approach and is static scenery. Godot tests the aisle between rows. Separate geometry and proxy checks cover every listed port.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
