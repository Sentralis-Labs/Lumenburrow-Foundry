# Street Basketball Court · 0.1.0

[Contact sheet](../showcase/halfpark-v0.1.0-contact-sheet.png) · [Demo](../previews/halfpark/halfpark-v0.1.0-preview.png) · [Catalog](../catalog/halfpark.json) · [Recipe](../source/halfpark.py)

## Foundry Classic · Pickup game

Build a 12 × 10 m painted court with a 2 m strip on either side. Seat the gate, basket and fence on the 0.104 m surface. The rim centerline is 3.05 m above the paint. These compact markings suit a pickup game. The proxy boxes support pedestrian movement. Supply separate rim, net and scoring logic for ball physics. Place [sideline equipment](BENCHLINE.md) outside the fence.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
