# Sea Cave Blowholes and Skylights · 0.1.0

[Contact sheet](../showcase/blowarch-v0.1.0-contact-sheet.png) · [Demo](../previews/blowarch/blowarch-v0.1.0-preview.png) · [Catalog](../catalog/blowarch.json) · [Recipe](../source/blowarch.py)

## Foundry Classic · Caves and mining

Use the crowned well, tapered flue, twin eye vault and broken aperture to vary the light along a coastal route. The second row alternates a single surge, a sheet of spray, a quiet foam basin and staggered vents. The openings are modeled into the roofs. Add lighting in the game engine. Water, foam and spray are static.

Snap centers 4 m apart along X and match the tread endpoints at local Godot (±2, 0.72, 0). The dry lane preserves at least 1.4 m of width and 2.1 m of headroom. Proxies cover walking surfaces, columns, vent mouths and rubble for ground-level traversal. Add roof collision separately for climbing, jumping above the marked clearance or flying.

Import the original CC0 GLBs in meters with +Y up, ground pivots and vertex colors. Proxy boxes have local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Blender 5.3.0 renders the chambers and assembly. Hosted checks cover connected parts, six passage joins, the dry lane envelope, Godot 4.8 stable imports, proxy centers and a capsule sweep through the four roofed chambers. Roblox Studio compatibility remains untested.
