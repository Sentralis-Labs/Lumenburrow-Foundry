# Tavern Dining Alcoves · 0.1.0

[Contact sheet](../showcase/alebooth-v0.1.0-contact-sheet.png) · [Demo](../previews/alebooth/alebooth-v0.1.0-preview.png) · [Catalog](../catalog/alebooth.json) · [Recipe](../source/alebooth.py)

## Foundry Classic · Architecture and interiors

Use four interchangeable 2 m bays to enclose a private dining room. The built-in canopy settle, plate dresser, tied curtain and window seat share cream plaster and oak posts. Put the two-place pedestal 1.265 m in front of the settle. Face the opposing benches toward a clear aisle and arrange the three-leaf screen and spindle rail to divide the room.

### Snap points

The recipe’s `sockets` map gives local Godot coordinates in meters for `snug`, `dresser`, `drape` and `oriel`. Each module faces +Z. Align the floor pivots 2 m apart along X so adjoining sockets meet.

| Socket | Position | Fit |
| --- | --- | --- |
| left | (−1, 0, 0) | Previous bay’s right post |
| right | (1, 0, 0) | Next bay’s left post |
| top | (0, 2.6, 0) | Ceiling underside |

The side posts meet at a 224 mm deep seam. The 2 m horizontal spacing also fits [Modular Timber Buildings](TIMBERCROSS.md), whose 2.5 m walls need a 100 mm filler above them to reach this ceiling. Raise floor pivots 0.12 m when using the pegged oak floor. The four freestanding pieces fit within a 2 m width but do not have wall sockets.

### Import and clearance

Use the CC0-1.0 GLBs with vertex colors and ground pivots. Build static collision from the catalog centers and full sizes. The curtain has a 1 m wide clear center up to 2.12 m. In the demonstration, the player moves along X = 1 from Godot Z = 2.16 to −2.68. Convert recipe placements from (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees about +Y.

Hosted Blender 5.3.0 renders the arrangement. Godot 4.8 stable checks import, collision proxy centers and the route with a 0.6 m wide capsule. All furniture, ties and table settings are static. Roblox Studio compatibility is untested.
