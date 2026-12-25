# Basalt Dungeon Bridge and Floors · 0.1.0

<a name="nightspan--010"></a>

[Contact sheet](../showcase/nightspan-v0.1.0-contact-sheet.png) · [Demo](../previews/nightspan/nightspan-v0.1.0-preview.png) · [Catalog](../catalog/nightspan.json) · [Recipe](../source/nightspan.py)

Joins are 2 m wide at 0.50 m above the pivot. Center pieces on a 4 m grid. The elbow turns from west to north in author space. Stairs rise 1.05 m eastward, so raise the next pivot that far. The main demo checks an 11.2 m straight crossing in Godot. The stair display illustrates placement only. Implement step handling in your controller.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
