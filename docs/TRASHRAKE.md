# Waterworks Debris Machinery · 0.1.0

[Contact sheet](../showcase/trashrake-v0.1.0-contact-sheet.png) · [Demo](../previews/trashrake/trashrake-v0.1.0-preview.png) · [Catalog](../catalog/trashrake.json) · [Recipe and sockets](../source/trashrake.py)

## Foundry Classic · Caves and mining

Build an underground screening hall beside the [flooded channels](UNDERFLOW.md). Separate branches with the traveling rake and twin shaft breaker. Use the drum, grit cone and weed rotor for the screening line. The spray deck, roller press and compactor depict the waste handling side.

Each machine stands on a 2 × 1.5 m sill. Match the recipe’s left and right sockets at (−1, 0.071, 0) and (1, 0.071, 0) in local Godot XYZ meters. The 2 m pitch fits two stations along a 4 m gallery. The demo places four machines per row, 4 m between row centers. Keep the 2.5 m aisle clear and leave at least 2.1 m of headroom along the walking route. Allow 2.7 m ceiling height above the tallest machine.

All machinery, including the spray streams, is static. The catalog boxes block each station as a single game obstacle. They do not simulate moving parts or flowing water. Place the original CC0 GLBs with +Y up, ground pivots and vertex colors. Use local centers and full sizes for collision boxes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Hosted checks cover connected parts, six seams, aisle dimensions, Godot 4.8 stable imports, proxy centers and capsule clearance. Blender 5.3.0 renders the hall and isolated previews. Roblox Studio compatibility remains untested.
