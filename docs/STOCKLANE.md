# Livestock Transfer Lanes · 0.1.0

[Contact sheet](../showcase/stocklane-v0.1.0-contact-sheet.png) · [Demo](../previews/stocklane/stocklane-v0.1.0-preview.png) · [Catalog](../catalog/stocklane.json) · [Recipe](../source/stocklane.py)

## Foundry Classic · Farms and food production

Build a controlled route from a flared entrance through the transfer arch to a screening lane. Use a sweep or chamfered return to turn toward author +Y. In the demo the rear sweep rotates 180 degrees to accept the front return and exit to the right. Gate leaves are fixed. The front straight receives a Godot capsule sweep. Geometry checks cover a 1.3 m wide lane in the straights and a narrower 0.74 m lane through each turn. Larger animals require separate clearance checks.

Join 3 m bays along X on a 0.108 m high floor. These are static farm scenes. Keep gameplay controls separate.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
