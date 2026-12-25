# Courtyard Koi Pond · 0.1.0

<a name="cinnapool--010"></a>

[Contact sheet](../showcase/cinnapool-v0.1.0-contact-sheet.png) · [Demo](../previews/cinnapool/cinnapool-v0.1.0-preview.png) · [Catalog](../catalog/cinnapool.json) · [Recipe](../source/cinnapool.py)

The water surface is .548 m above the base. Place the koi at .522 m, iris bed at .492 m and stepping disks at .063 m. The fish form a single static shoal. Add swimming logic and water collision separately.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
