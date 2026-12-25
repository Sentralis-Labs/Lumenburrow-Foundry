# Voxel Quarry Terraces · 0.1.0

[Contact sheet](../showcase/cutbank-v0.1.0-contact-sheet.png) · [Demo](../previews/cutbank/cutbank-v0.1.0-preview.png) · [Catalog](../catalog/cutbank.json) · [Recipe](../source/cutbank.py)

## Foundry Voxel · Rail quarry

Snap to a 1/16 m grid. Place a 4 m incline centered at X = −2, a terrace at 1 and a recessed loading ledge at 3. Keep all three at author depth 3. The 16 risers climb 1 m in 6.25 cm steps. Allow a step height of at least 6.25 cm or supply a controller ramp. The hosted test samples floor height and capsule clearance at 128 positions, including the last five where a 30 cm radius capsule must stop at the retaining end. It does not simulate a particular player controller.

Center [Voxel Ore Tram](ORETRAM.md) track on depth 0 through the portal at X = −5. The opening is 2.5 m wide and 3 m tall. Godot sweeps a conservative loaded wagon envelope along X at the 0.25 m rail height and checks that an overheight load is blocked. The tram is optional and packaged separately.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
