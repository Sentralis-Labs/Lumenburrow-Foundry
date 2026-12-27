# Retro Orbital Cargo Inspection Drones · 0.1.0

[Contact sheet](../showcase/probetug-v0.1.0-contact-sheet.png) · [Demo](../previews/probetug/probetug-v0.1.0-preview.png) · [Catalog](../catalog/probetug.json) · [Recipe](../source/probetug.py)

## Foundry Retro · Roads and transportation

Face the sensor pods toward cargo along negative author Y. These uncrewed vehicles are shown in parked poses. All moving parts and lights are static. Use the single box for broad phase collision.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
