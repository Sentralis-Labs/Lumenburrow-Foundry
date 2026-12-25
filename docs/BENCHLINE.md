# Basketball Sideline Equipment · 0.1.0

[Contact sheet](../showcase/benchline-v0.1.0-contact-sheet.png) · [Demo](../previews/benchline/benchline-v0.1.0-preview.png) · [Catalog](../catalog/benchline.json) · [Recipe](../source/benchline.py)

## Foundry Classic · Sideline kit

Use the [court](HALFPARK.md) origin for the two equipment strips. Lower all pieces by 0.104 m for flat ground. The score display and gear are static. See the [Pixel sprites](STREETSHOT.md) for a dribbling ball.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
