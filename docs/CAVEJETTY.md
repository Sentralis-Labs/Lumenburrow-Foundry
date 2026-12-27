# Intertidal Access Pontoons · 0.1.0

[Contact sheet](../showcase/cavejetty-v0.1.0-contact-sheet.png) · [Demo](../previews/cavejetty/cavejetty-v0.1.0-preview.png) · [Catalog](../catalog/cavejetty.json) · [Recipe](../source/cavejetty.py)

## Foundry Classic · Caves and mining

Align the ground pivots at 4 m intervals along X. The deck sits 0.72 m above the pivot and ends at X = ±2 m with 1.4 m of clear width. Guide piles, handlines and the ladder sit beside this path. The canopy requires 3.34 m from the pivot to the cave roof.

Use the side finger junction to add a spur at local Godot Z = −2 m. Place another bay 4 m toward −Z with 90° yaw. The alternating ochre boards mark the main route. The glass insert is opaque teal geometry. Buoyancy, climbing, throwing the life ring and hinge movement require game logic.

Import these original CC0-1.0 GLBs in meters with vertex colors and +Y up. Add the catalog boxes using their local centers and full sizes. Convert each placement from (X, depth, elevation, yaw) to (X, elevation, −depth), then apply yaw in degrees about Y.

Blender 5.3.0 renders the arrangement. Hosted checks compare deck ends and clearance. Godot 4.8 stable tests the proxy centers and both through routes with a 0.6 m wide capsule. Roblox Studio is untested.
