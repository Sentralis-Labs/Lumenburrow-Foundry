# Gaoler Station Furnishings · 0.1.0

[Contact sheet](../showcase/gaolpost-v0.1.0-contact-sheet.png) · [Demo](../previews/gaolpost/gaolpost-v0.1.0-preview.png) · [Catalog](../catalog/gaolpost.json) · [Recipe](../source/gaolpost.py)

## Foundry Classic · Gaoler station

Place furniture at 125 mm on the [gallery floor](IRONWRIT.md). Keep the pallet to the left and the desk, stool and keys on the right. These static illustrations use simplified collision boxes. Supply scene lighting separately for the lamp.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
