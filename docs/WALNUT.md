# Modular Stairs and Storage · 0.1.0

<a name="walnut--010"></a>

[Contact sheet](../showcase/walnut-v0.1.0-contact-sheet.png) · [Demo](../previews/walnut/walnut-v0.1.0-preview.png) · [Catalog](../catalog/walnut.json) · [Recipe](../source/walnut.py)

Each flight rises 1.28 m over 2.88 m with eight 0.16 m rises and 0.36 m treads. Place rails 0.684 m either side at 0.16 m elevation. Place the landing 2.16 m along author Y. The right side is open for a quarter turn. The cupboard faces right. The Godot fixture sweeps a 1.8 m capsule up and forward at each step, verifies support with downward rays, then checks landing clearance. Use a step-capable movement controller in game.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
