# Voxel Crypt Turntable · 0.1.0

[Contact sheet](../showcase/crossrotor-v0.1.0-contact-sheet.png) · [Demo](../previews/crossrotor/crossrotor-v0.1.0-preview.png) · [Catalog](../catalog/crossrotor.json) · [Recipe](../source/crossrotor.py)

## Voxel · Crypt crossing

Extract crossrotor-v0.1.0-demo.zip from the hosted artifact. Open project.godot in Godot 4.8. Space pauses or resumes the automatic 16-second cycle. The lever is scenery. The demonstration uses script-controlled gates, bridge and collision shapes. It does not carry a player during rotation.

Use the 1/16 m grid. Place the span on the 0.5625 m bearing and the four landing centers 3.8125 m from the axis. The deck surface is 0.875 m high. The collision surface spans the decorative relief. Allow one grid cell of clearance at either end. Keep all four approaches blocked between stops.

[Burial hall](BURIAL.md) · [Crossing sprites](CRYPTSIGNS.md)

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
