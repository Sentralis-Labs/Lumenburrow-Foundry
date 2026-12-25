# Modular Citadel Walls · 0.1.0

<a name="crownscar--010"></a>

[Contact sheet](../showcase/crownscar-v0.1.0-contact-sheet.png) · [Demo](../previews/crownscar/crownscar-v0.1.0-preview.png) · [Catalog](../catalog/crownscar.json) · [Recipe](../source/crownscar.py)

The three wall spans use 2 m centers. Allow 4 m for the passage, with its pivot at the middle of the opening. Attach the buttress 0.736 m forward of a flat span. The pier extends 0.547 m past its center at the main shaft. The parapet slit is visual only. Run `python3 -m tools.check_crownscar` on the hosted runner to measure the joins.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
