# Voxel Ore Tram · 0.1.0

[Contact sheet](../showcase/oretram-v0.1.0-contact-sheet.png) · [Demo](../previews/oretram/oretram-v0.1.0-preview.png) · [Catalog](../catalog/oretram.json) · [Recipe](../source/oretram.py)

## Foundry Voxel · Ore haulage

Extract oretram-v0.1.0-demo.zip from the hosted artifact. Open project.godot in Godot 4.8 and run the eight-second loop. The lead wagon arrives loaded and tips toward the bunker. The empty wagon follows at 2.5 m center spacing. The shrinking ore block illustrates discharge along a scripted path. It is a demo effect with no separate inventory ID or granular physics.

Place 2 m track sections along X. Wheels sit on the 0.25 m rail surface at a 1 m gauge. The hopper starts 1 m above the bogie origin and rotates around X at 1.5 m above that origin. Keep the bearing ends in contact. The 481-pose test uses imported hopper bounds against the underframe deck and side supports. The carriage uses a simplified proxy and the tipping vessel has no static collider.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
