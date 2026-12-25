# Night Train Dining Car · 0.1.0

[Contact sheet](../showcase/buffetcar-v0.1.0-contact-sheet.png) · [Demo](../previews/buffetcar/buffetcar-v0.1.0-preview.png) · [Catalog](../catalog/buffetcar.json) · [Recipe](../source/buffetcar.py)

## Foundry Cozy · Dining layout

Space the banquette pivots 2.12 m apart facing each other. Center the table between them and place the lamp 0.801 m above the floor. Seat cushions are 0.468 m high. Keep a clear center aisle between dining and service areas. The trolley and pantry hatch are static scenery. See the [sleeper](BERTH.md) and [porter sprites](NIGHTPORTER.md).

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
