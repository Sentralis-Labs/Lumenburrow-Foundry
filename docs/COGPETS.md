# Windup Toy Animals · 0.1.0

[Contact sheet](../showcase/cogpets-v0.1.0-contact-sheet.png) · [Demo](../previews/cogpets/cogpets-v0.1.0-preview.png) · [Catalog](../catalog/cogpets.json) · [Recipe](../source/cogpets.py)

## Foundry Cozy · Tabletop animals

The winding bows and toy mechanisms are static. Use the [toy shop](SPRINGCASE.md) display positions at 910 mm on the counter and 650 mm on the front step. For gameplay pickups attach a trigger sized to the toy. No collision is supplied for these small display objects.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
