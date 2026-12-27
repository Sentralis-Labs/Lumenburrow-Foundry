# Wooden Marble Run Tracks · 0.1.0

[Contact sheet](../showcase/rollpath-v0.1.0-contact-sheet.png) · [Demo](../previews/rollpath/rollpath-v0.1.0-preview.png) · [Catalog](../catalog/rollpath.json) · [Recipe](../source/rollpath.py)

## Classic · Sports and recreation

Track beds are 80 mm wide with 56 mm of clear channel. Each running surface sits 17 mm above its support. The ports table in the source gives X, depth, tangent in radians and base elevation in meters. For a continuous run, place a straight section at the origin, an elbow at (0.1, 0, 0), then a straight section rotated 90° at (0.2, 0.2, 0) in author coordinates. The eased descent and spiral each drop 100 mm.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. These props have no proxy boxes. Add custom channel collision and moving parts to simulate a run. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks import and clearance along the demo aisle. No Studio session or release.
