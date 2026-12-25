# Marsh Hut and Walkways · 0.1.0

<a name="reedbend--010"></a>

[Contact sheet](../showcase/reedbend-v0.1.0-contact-sheet.png) · [Demo](../previews/reedbend/reedbend-v0.1.0-preview.png) · [Catalog](../catalog/reedbend.json) · [Recipe](../source/reedbend.py)

All landings are 0.72 m above ground. The span is 2.40 m long and shares its center line at both ends. Place the platform 2.10 m behind the span and the ramp 2.40 m forward. Use the segmented deck and rail colliders. The demo checks a 0.60 m wide supported corridor over the span to the platform, plus the level entry through the hut doorway. The 18 cm stairs and segmented ramp need a step-capable controller. No character locomotion test is implied.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
