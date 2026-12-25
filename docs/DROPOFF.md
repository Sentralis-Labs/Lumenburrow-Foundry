# Urban Recycling Station · 0.1.0

[Contact sheet](../showcase/dropoff-v0.1.0-contact-sheet.png) · [Demo](../previews/dropoff/dropoff-v0.1.0-preview.png) · [Catalog](../catalog/dropoff.json) · [Recipe](../source/dropoff.py)

## Classic · Public forecourt

Place the five collection points along the back edge of the aisle. Each uses a different opening shape. The sorting counter faces the return kiosk across the aisle. The round scanner center sits 1.212 m above the ground. The paper slot is wider than 85 cm and the garment chute is wider than 80 cm. The graphics are unbranded.

The inlets are visual details on static scenery. Supply your own triggers or exchange logic. [Recovery depot](RECOVERY.md) · [Pixel return sequence](SORTABLES.md)

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
