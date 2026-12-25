# Voxel Forge Equipment · 0.1.0

<a name="embergrid--010"></a>

[Contact sheet](../showcase/embergrid-v0.1.0-contact-sheet.png) · [Demo](../previews/embergrid/embergrid-v0.1.0-preview.png) · [Catalog](../catalog/embergrid.json) · [Recipe](../source/embergrid.py)

## Foundry Voxel · Basalt forge

Model with integer cell extents and a 6.25 cm cell. Use stepped silhouettes and large contiguous faces. Basalt and plum define mass, blue steel identifies tools, and orange and lemon mark hot metal. Give the water its own turquoise highlight. Use flat vertex colors for the stepped details. This pilot has no texture dependency or emissive lighting. Inspect the anvil horn and flame steps against the dark kiln throat.

Set a 0.0625 m translation snap and quarter turns for modular alignment. The demo rotates the freestanding anvil for display. Keep the center aisle clear between the kiln and the ingot rack. Proxies cover the working volumes. The hammer sign is decorative. Fire and water are static geometry.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
