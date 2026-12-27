# Roadside Rest Paddocks · 0.1.0

[Contact sheet](../showcase/restpen-v0.1.0-contact-sheet.png) · [Demo](../previews/restpen/restpen-v0.1.0-preview.png) · [Catalog](../catalog/restpen.json) · [Recipe](../source/restpen.py)

## Foundry Classic · Farms and food production

Line a roadside enclosure with an open entry and special rest bays for tying, rubbing, lying down and shelter. Break up the long fence with a planted boundary, mineral blocks and hanging strips. Leave the 1.3 m lane unobstructed. Use separate game logic for animal behavior.

Join 3 m bays along X on a 0.108 m high floor. These are static farm scenes. Keep gameplay controls separate.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
