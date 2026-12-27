# Oak Stairwells and Gallery Landings · 0.1.0

[Contact sheet](../showcase/stairbay-v0.1.0-contact-sheet.png) · [Demo](../previews/stairbay/stairbay-v0.1.0-preview.png) · [Catalog](../catalog/stairbay.json) · [Recipe](../source/stairbay.py)

## Classic · Architecture and interiors

Each half flight rises 1.3 m across eight 250 mm treads. Set a landing at 1.1375 m elevation so its walking surface meets the top step. Turn the next flight 180 degrees and raise it by 1.3 m to reach the next 2.6 m floor. Each tread uses a stepped proxy. Controller step height and handrail clearance need gameplay tuning.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
