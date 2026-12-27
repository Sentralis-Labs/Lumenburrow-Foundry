# Cinnamon Harvest and Drying Yard · 0.1.0

[Contact sheet](../showcase/quillyard-v0.1.0-contact-sheet.png) · [Assembled yard](../previews/quillyard/quillyard-v0.1.0-preview.png) · [Catalog](../catalog/quillyard.json) · [Recipe](../source/quillyard.py)

## Foundry Classic · Farms and food production

Use the green and copper coppice as a repeatable field plant. Group the harvest hooks, rubbing horse and peeling clamp near the field edge. Arrange the hanging strips and open quill cradle on opposite sides of the central lane. The stepped gauge and screw press mark the packing end of the yard. For a neighboring workshop, see [Spice Processing Equipment](BARKMILL.md).

The hanging bark, curled quills, handles and tools belong to their fixtures. All eight models are static. The three plant placements in the demonstration use one asset ID.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. The recipe provides X, depth, elevation and yaw in degrees. Place models in Godot at (X, elevation, −depth). Add the static collision proxies using the local centers and full sizes from the catalog. Leave the lane along Z = 0 open between the two rows.

Hosted Blender 5.3.0 renders the previews. Godot 4.8 stable checks dimensions, collision proxy centers and a capsule route. Roblox Studio remains untested.
