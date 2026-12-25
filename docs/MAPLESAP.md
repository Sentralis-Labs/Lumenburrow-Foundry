# Maple Sap Collection Equipment · 0.1.0

[Contact sheet](../showcase/maplesap-v0.1.0-contact-sheet.png) · [Demo](../previews/maplesap/maplesap-v0.1.0-preview.png) · [Catalog](../catalog/maplesap.json) · [Recipe](../source/maplesap.py)

## Foundry Cozy · Maple harvest

Use the red enamel, pale green metal and rounded golden wood as cues for a late-winter camp. Keep the maple bare. Its spile faces +Z. Set the pail origin 0.51 m toward +Z and 0.849 m above the tree base. The raised bail sits across the spile behind its stop. The sled deck is 0.3215 m high. The second pail sits on its boards, with the yoke separately on the ground.

Keep the center aisle along X = 0 clear. The flue and bare branches extend beyond the low movement boxes. The pail, yoke, harness and filter do not simulate fluid or motion. The Godot demo checks the approach path. The source test checks the hanging grip and deck elevation.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
