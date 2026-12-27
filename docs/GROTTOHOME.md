# Sea Cave Bivouac Fixtures · 0.1.0

[Contact sheet](../showcase/grottohome-v0.1.0-contact-sheet.png) · [Assembled camp](../previews/grottohome/grottohome-v0.1.0-preview.png) · [Catalog](../catalog/grottohome.json) · [Recipe](../source/grottohome.py)

## Foundry Classic · Caves and mining

Place the driftwood deck on the cave floor, then use the same center and yaw for the sling berth and spray fly at an elevation of 0.34 m above its base. The shelter and berth each have their own feet and can also stand alone.

Group the dive suits and wash bladder near the shoreline. Put the galley, foot bath and dry sacks across the lane. The demo leaves a 1.9 m clear central path. The kettle, wash tap, clothing and hanging gear are fixed scenery.

Import the original CC0-1.0 GLBs with vertex colors, meter units, ground pivots and +Y up. The recipe gives X, depth, elevation and yaw in degrees. Use (X, elevation, −depth) in Godot. Add the static collision boxes separately with catalog centers and full sizes.

Hosted Blender 5.3.0 renders the camp and individual props. Checks include connected geometry, shelter and berth contacts, Godot 4.8 stable proxy centers and a capsule traversal. Roblox Studio remains untested.
