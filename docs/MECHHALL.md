# Mechanical Science Exhibits · 0.1.0

[Contact sheet](../showcase/mechhall-v0.1.0-contact-sheet.png) · [Demo](../previews/mechhall/mechhall-v0.1.0-preview.png) · [Catalog](../catalog/mechhall.json) · [Recipe](../source/mechhall.py)

## Foundry Classic · Public services and utilities

Build a science gallery with a central visitor aisle between two rows. The crank gears, pendulum wave, pulley weights and flywheel demonstrate rotational and periodic motion. Place the gravity track, spring gauge, pan balance and truss bridge along the other row.

The exhibits are static teaching props. Cranks, weights and rollers share the display mesh. For interactive exhibits, separate moving parts in the editable recipe before adding animation or constraints. The catalog uses solid box proxies for visitor clearance.

Import the original CC0 GLBs in meters with +Y up, ground pivots and vertex colors. Use each collision box’s local center and full size. The layout gives author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Blender 5.3.0 renders the models and gallery. Godot 4.8 stable checks the imports, proxy centers and capsule clearance along the central aisle. Roblox Studio compatibility remains untested.
