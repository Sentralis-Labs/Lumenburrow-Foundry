# Voxel Waterworks Equipment · 0.1.0

[Contact sheet](../showcase/siltworks-v0.1.0-contact-sheet.png) · [Demo](../previews/siltworks/siltworks-v0.1.0-preview.png) · [Catalog](../catalog/siltworks.json) · [Recipe](../source/siltworks.py)

## Foundry Voxel · Water distribution

Lay out stations on the same 0.125 m grid as the [aqueduct](HIGHWATER.md). The spout pours from 1.375 m into a basin at 0.25 m. The four service treads rise 0.25 m each. Keep the hoist clear of the inspection route. All water is static geometry. The [sprite companion](SUNSPILL.md) includes an animated outlet.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
