# Orchard Post Office Furniture · 0.1.0

[Contact sheet](../showcase/postroom-v0.1.0-contact-sheet.png) · [Demo](../previews/postroom/postroom-v0.1.0-preview.png) · [Catalog](../catalog/postroom.json) · [Recipe](../source/postroom.py)

## Sorting room

Keep an aisle along X = 0 between the wrapping desk and the mailbag. Place the letter scale at bench height (0.9175 m), 0.39 m left of the desk midpoint. The desk, cubbies and scale share the orchard post office’s cream paper, mint enamel and red seals. The bag rim and inner lining are intentionally concave.

The parcel hatch faces +Z. The GLB and movement boxes show the open position. For a folding panel use the separate flap(angle) recipe with its X axis through (0, 1.053, 0.39) in Godot coordinates. Zero degrees closes it and 90 degrees lowers it. Keep 1.21 m clear in front of the origin. The source test samples 31 angles, checking the two hinge contacts, panel width and vertical clearance. Update the panel proxy when animating it in a game.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
