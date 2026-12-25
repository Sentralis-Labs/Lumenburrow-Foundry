# Voxel Rune Decoding Equipment · 0.1.0

[Contact sheet](../showcase/keyglyph-v0.1.0-contact-sheet.png) · [Demo](../previews/keyglyph/keyglyph-v0.1.0-preview.png) · [Catalog](../catalog/keyglyph.json) · [Recipe](../source/keyglyph.py)

## Voxel · Archive puzzle

Place the equipment on the 0.25 m [archive floor](RUNEHALL.md). The Eye reader, Arrow key and Trident dial correspond to the green, gold and coral crystals from left to right. The [Pixel signs](RUNESPARK.md) use the same five-cell patterns. The props are static. Add input handling and puzzle state in the receiving game.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
