# Bus Boarding Alignment · 0.1.0

[Contact sheet](../showcase/busboard-v0.1.0-contact-sheet.png) · [Demo](../previews/busboard/busboard-v0.1.0-preview.png) · [Catalog](../catalog/busboard.json) · [Recipe](../source/busboard.py)

## Foundry Classic · Roads and transportation

Use the posts, lamps and mirror for a driver approach scene. Add a height comparator, roller guide and stop bar at the curb. Aim the overhead vane toward the paired door posts and chevrons. The indicators are unlit geometry with no vehicle physics.

Join static 3 m bays along X on a 0.18 m high floor. Keep the 1.4 m central lane free to a height of 2.2 m. Surface markings stand up to 15 mm above deck. These are fictional game scenery.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
