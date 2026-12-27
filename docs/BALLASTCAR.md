# Ballast and Track Works Wagons · 0.1.0

[Contact sheet](../showcase/ballastcar-v0.1.0-contact-sheet.png) · [Demo](../previews/ballastcar/ballastcar-v0.1.0-preview.png) · [Catalog](../catalog/ballastcar.json) · [Recipe](../source/ballastcar.py)

## Foundry Classic · Roads and transportation

Build a works train with a stone hopper, two tipping skips, shoulder plow and dust control tanker. Use the crane beside wagons carrying sleepers, rails and cable reels. All eight wagons are linked. Cargo and machinery are fixed.

Center on [Branchpin straight track](BRANCHPIN.md), 2.2 m beyond its start on X. Wheels run at lateral offsets ±0.6 m. Place the pivot on rail heads 0.24 m above track origin. Space vehicles 4.4 m apart. Couplers on linked vehicles meet 0.651 m above rail heads. Demonstration vehicles are shown at track elevation without track geometry. These are static assets with simplified obstacle proxies. Running gear and curve behavior are game-specific.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, rail height, wheel centers and coupler alignment, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
