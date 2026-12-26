# Voxel Reclamation Machinery · 0.1.0

[Contact sheet](../showcase/ramworks-v0.1.0-contact-sheet.png) · [Demo](../previews/ramworks/ramworks-v0.1.0-preview.png) · [Catalog](../catalog/ramworks.json) · [Recipe](../source/ramworks.py)

## Foundry Voxel · Crafts and workshops

Align frame and ram at the same X and Z in Godot. Move the ram base between 0.5 and 2 m above the floor. Bed height is 0.375 m. Use a 0.125 m grid.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.

## Reclamation press

[Preview](../previews/reclamation/reclamation-press-v0.1.0-preview.png) · [Interactive Godot project](../engines/reclamation)

Run the reclamation-press-v0.1.0 artifact in Godot 4.8 stable. Press Space to cycle the press, N for the next appliance and R to reload. For a source checkout, copy the ramworks and junkbin directories from portable into engines/reclamation/models.

The ram moves between fixed stops. Its moving plate and the static bed have collision. At contact the solid appliance gives way to decorative pieces that clear two seconds after the return stroke. This scripted effect uses consecutive groups of twelve triangles from the original box exports. Preserve their ordering when rebuilding. The fragments have no physics bodies. Only the press and appliance are interactive.
