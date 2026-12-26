# Retro Electric Streetcars · 0.1.0

[Contact sheet](../showcase/railshift-v0.1.0-contact-sheet.png) · [Demo](../previews/railshift/railshift-v0.1.0-preview.png) · [Catalog](../catalog/railshift.json) · [Recipe](../source/railshift.py)

## Foundry Retro · Roads and transportation

Static vehicles for city streets. Align along Y in the authoring scene. Wheel centers follow a 1.5 m track gauge. Place the wheel base 0.205 m above the track tile origin. The double deck car needs 4.92 m of clearance above rail height.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
