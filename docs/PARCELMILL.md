# Parcel Sorting Line · 0.1.0

[Contact sheet](../showcase/parcelmill-v0.1.0-contact-sheet.png) · [Demo](../previews/parcelmill/parcelmill-v0.1.0-preview.png) · [Catalog](../catalog/parcelmill.json) · [Recipe](../source/parcelmill.py)

## Foundry Cozy · Sorting line

Extract parcelmill-v0.1.0-demo.zip from the hosted artifact and open project.godot in Godot 4.8. Left and Right choose the next bin. Press Space once to hold the next parcel at the gate and again to release it. Automatic routing alternates bins. Parcels follow scripted paths. A moving query box tracks gate clearance.

Space modules 1.5 m apart along X from −3 to 0. Turn the two slides ±90° at depths ±1.5 and place bins at ±3. The deck drops from 0.9 m to the 0.4 m landing.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
