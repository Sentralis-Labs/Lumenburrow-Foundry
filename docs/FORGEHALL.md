# Modular Voxel Forge Hall · 0.1.0

[Contact sheet](../showcase/forgehall-v0.1.0-contact-sheet.png) · [Demo](../previews/forgehall/forgehall-v0.1.0-preview.png) · [Catalog](../catalog/forgehall.json) · [Recipe](../source/forgehall.py)

## Foundry Voxel · Smelting hall

Snap basalt walls and grates to 3 m bays on a 1/16 m grid. Stand the Voxel Forge Equipment at 0.1875 m on the grate. Seat roof panels at 3 m. Keep the central 1.75 m opening clear below the stepped arch at 2.1875 m. The demo leaves part of the roof open. The grate and vents have no particle effects.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
