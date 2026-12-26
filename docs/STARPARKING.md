# Retro Drive-In Cinema · 0.1.0

[Contact sheet](../showcase/starparking-v0.1.0-contact-sheet.png) · [Demo](../previews/starparking/starparking-v0.1.0-preview.png) · [Catalog](../catalog/starparking.json) · [Recipe](../source/starparking.py)

## Foundry Retro · Shops and hospitality

Place the screen on the negative Y side of the lot in author coordinates. Rotate the screen half a turn so its cream face points toward the stalls. Center each car on the 0.12 m pavement inside the stall lines.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
