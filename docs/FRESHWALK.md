# Sidewalk Construction Modules · 0.1.0

<a name="freshwalk--010"></a>

[Contact sheet](../showcase/freshwalk-v0.1.0-contact-sheet.png) · [Demo](../previews/freshwalk/freshwalk-v0.1.0-preview.png) · [Catalog](../catalog/freshwalk.json) · [Recipe](../source/freshwalk.py)

Repeat the two paving sections at 3 m centers. The curb has a 1.472 m dropped section and stepped collision approximating its incline. Configure step behavior in your controller.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
