# Night Train Sleeper Compartment · 0.1.0

[Contact sheet](../showcase/berth-v0.1.0-contact-sheet.png) · [Demo](../previews/berth/berth-v0.1.0-preview.png) · [Catalog](../catalog/berth.json) · [Recipe](../source/berth.py)

## Foundry Cozy · Sleeper layout

Place opposing panels 4.08 m apart and turn the near one 180°. The berth faces into the aisle. Put the ladder 0.4995 m forward of the berth pivot and 0.604 m to the right so the hooks meet the upper bed. The opposite wall carries the blind, shelf and basin. Use the recipe elevations for these static fittings. Continue the corridor with the [dining car](BUFFETCAR.md).

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
