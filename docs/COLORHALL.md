# Optics and Color Science Gallery · 0.1.0

[Contact sheet](../showcase/colorhall-v0.1.0-contact-sheet.png) · [Demo](../previews/colorhall/colorhall-v0.1.0-preview.png) · [Catalog](../catalog/colorhall.json) · [Recipe](../source/colorhall.py)

## Foundry Classic · Public services and utilities

Build a science center with two rows of hands-on displays. Place the periscope, spectrum lightbox, shadow theater and crank wheel along the back wall. The kaleidoscope, parabolic reflector, filter fan and sliding moiré grating form the second row. Leave a clear aisle along X. The periscope needs 2.43 m of vertical clearance.

These props show the exhibits at rest. The ray paths, mirror patterns and colored shadows are opaque geometry. The displays have no moving parts or real-time optical effects. For an interaction prototype, start with the orange slider on the grating or the crank on the wheel and split those parts from the recipe before adding controls.

Use the original CC0-1.0 GLBs in meters with +Y up and ground pivots. Preserve vertex colors. Add the catalog's simplified static collision boxes separately using local centers and full sizes. Layout tuples are X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the exhibits. Godot 4.8 stable checks the imports, proxy centers and a capsule route. Roblox Studio compatibility is untested.
