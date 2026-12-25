# Clockmaker Toy Shop · 0.1.0

[Contact sheet](../showcase/springcase-v0.1.0-contact-sheet.png) · [Demo](../previews/springcase/springcase-v0.1.0-preview.png) · [Catalog](../catalog/springcase.json) · [Recipe](../source/springcase.py)

## Foundry Cozy · Display layout

Place the [bear, frog and duck](COGPETS.md) on the counter and the remaining toys on the front tier. Center each at 500 mm intervals. The blue glass is stylized opaque geometry and the clock hands are static.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
