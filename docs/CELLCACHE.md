# Voxel Expedition Supply Caches · 0.1.0

[Contact sheet](../showcase/cellcache-v0.1.0-contact-sheet.png) · [Demo](../previews/cellcache/cellcache-v0.1.0-preview.png) · [Catalog](../catalog/cellcache.json) · [Recipe](../source/cellcache.py)

## Foundry Voxel · Landscapes and trails

Build a supply camp on the 125 mm grid. Use high posts for grain and ration packs. Keep the low stone cache, water cans and cold chest along the delivery path.

Set props at 3 m intervals along X with 3.6 m between rows. The demonstration leaves a clear path of at least 1.54 m. These are fictional, static expedition props.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
