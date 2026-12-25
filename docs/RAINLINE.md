# Urban Bus Terminal · 0.1.0

<a name="rainline--010"></a>

[Contact sheet](../showcase/rainline-v0.1.0-contact-sheet.png) · [Demo](../previews/rainline/rainline-v0.1.0-preview.png) · [Catalog](../catalog/rainline.json) · [Recipe](../source/rainline.py)

The shelter has separate roof, post, back panel and bench proxies. The curb ramp uses eight collision steps. The route check covers the pedestrian aisle. Test ramp traversal in your game controller. The signs and ticket machine have no operator branding.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
