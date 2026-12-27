# Cozy Canal Lanterns · 0.1.0

[Contact sheet](../showcase/nooklamp-v0.1.0-contact-sheet.png) · [Demo](../previews/nooklamp/nooklamp-v0.1.0-preview.png) · [Catalog](../catalog/nooklamp.json) · [Recipe](../source/nooklamp.py)

## Foundry Cozy · Architecture and interiors

The lotus float and mooring light sit at the canal edge. Group the bridge lights, winding lamp post and reading shade along the path. The teapot night light, window garland and shell lamp fit the indoor side of a canal cottage.

Place the bases on the finished surface with 3 m centers in the demo. The lotus is stationary with its underside at water level. All light colors are painted and require a scene light for illumination. Collision covers the central fixtures.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
