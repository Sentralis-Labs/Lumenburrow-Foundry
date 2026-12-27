# Timber Shop Service Counters · 0.1.0

[Contact sheet](../showcase/hatchbay-v0.1.0-contact-sheet.png) · [Demo](../previews/hatchbay/hatchbay-v0.1.0-preview.png) · [Catalog](../catalog/hatchbay.json) · [Recipe and sockets](../source/hatchbay.py)

## Foundry Classic · Architecture and interiors

Combine any of four hatch frames with any of four counter inserts. The demo pairs a raised canopy with dry goods bins, concertina shutters with a roller bed, a payment grille with a till and a slatted shutter with a writing slope. Each separate GLB has a ground pivot. All mechanisms are static in the displayed pose.

### Snap a row

Use the recipe’s `sockets` table in **local Godot XYZ meters**, +Y up and +Z toward customers. The generic catalog records dimensions and proxy boxes. The recipe holds the connection points.

| Anchor | Local position | Placement |
| --- | --- | --- |
| Wall ends | (±1, 0, 0) | Match right to left at 2 m intervals |
| Beam ends | (±1, 2.6, 0) | Match top corners across the row |
| Wall receiver | (0, 0, 0.128) | Place the counter’s mount (0, 0, 0) here |
| Counter top limit | (0, 0.96, 0) | Maximum height, including the writing slope |

For a counter at a rotated wall, apply the receiver offset in the wall’s local frame. Each insert is 1.728 m wide between 136 mm posts. Preserve the 2.6 m beam height. The 2.5 m [timber house](TIMBERCROSS.md) and [shop facades](GILDEN.md) share the horizontal grid but need a 100 mm transition at the top. The [guildhall](PIKEHALL.md) uses wider bays. The [cottage furniture](OAKREST.md) can furnish the room behind the shop.

Import original CC0 GLBs with vertex colors. Build static collisions from the catalog’s local centers and full sizes. Layout tuples use author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). The example places walls at X = −3, −1, 1 and 3 with a visitor path at Z = 1.64 m.

Hosted tests check all sixteen fits by width and height, matching beam endpoints, connected geometry, Godot 4.8 stable imports and proxy clearance. Blender 5.3.0 renders the row. Roblox Studio compatibility remains untested.
