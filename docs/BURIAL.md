# Voxel Crypt Reliquary · 0.1.0

[Contact sheet](../showcase/burial-v0.1.0-contact-sheet.png) · [Demo](../previews/burial/burial-v0.1.0-preview.png) · [Catalog](../catalog/burial.json) · [Recipe](../source/burial.py)

## Voxel · Burial hall

Join the niche walls on 3 m centers. Set caskets at elevations of 0.25, 1.25 or 2.25 m, with their origins 0.16 m forward of each wall center. The caskets are decorative and the shelves use one solid wall proxy. The sarcophagus has an open central cavity with separate side and end proxies.

Use two beacons to mark the approach lane. The jade shapes use vertex colors and do not cast light. [Turntable](CROSSROTOR.md) · [Crossing sprites](CRYPTSIGNS.md)

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
