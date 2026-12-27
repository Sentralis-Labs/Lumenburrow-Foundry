# Plaster Room Niches and Beam Sockets · 0.1.0

[Contact sheet](../showcase/plasterbay-v0.1.0-contact-sheet.png) · [Demo](../previews/plasterbay/plasterbay-v0.1.0-preview.png) · [Catalog](../catalog/plasterbay.json) · [Recipe](../source/plasterbay.py)

## Classic · Architecture and interiors

Snap 2 m bays at the ground pivot. Joist pockets are centered at X = ±0.718 m and 2.38 m high. Fit a 100 × 160 mm beam end into each. The lintel reaches 2.6 m. Keep the bench and writing nook clear on the front side. See the source sockets_m table for local coordinates.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
