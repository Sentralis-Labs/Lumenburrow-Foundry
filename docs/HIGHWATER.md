# Voxel Sandstone Aqueduct · 0.1.0

[Contact sheet](../showcase/highwater-v0.1.0-contact-sheet.png) · [Demo](../previews/highwater/highwater-v0.1.0-preview.png) · [Catalog](../catalog/highwater.json) · [Recipe](../source/highwater.py)

## Foundry Voxel · Sandstone channels

Use 0.125 m grid cells and 3 m bay centers. Set the trough, branch or bend on a support at elevation 3 m. Each port is 1 m wide. From above in Godot, the straight piece runs along X, the elbow opens toward −X and +Z, and the branch joins ±X with +Z. Rotate in quarter turns. The staircase rises toward +Z by 3 m over twelve treads.

The arch leaves 2 m of width and 2.375 m under the spring line. The surface is solid color geometry. Pair with the [waterworks](SILTWORKS.md) for distribution and maintenance scenes.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
