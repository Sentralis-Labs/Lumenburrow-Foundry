# Port Service Skiffs · 0.1.0

[Contact sheet](../showcase/portskiff-v0.1.0-contact-sheet.png) · [Demo](../previews/portskiff/portskiff-v0.1.0-preview.png) · [Catalog](../catalog/portskiff.json) · [Recipe](../source/portskiff.py)

## Foundry Classic · Waterways and seafaring

Pose small craft around a harbor. The covered shuttle carries workers, the pole punt reaches shallow edges and the rescue sled has broad orange side tubes. Separate craft carry line, hull painting supplies, a light davit, marker lights and loose buoys. Outboards are fixed.

Stage each keel 0.32 m below the water surface. Deck height at 0.8 m above the origin matches a berth with 0.48 m of freeboard. These are fixed unbranded vessels in separate 4 m bays. Their obstacle boxes do not provide boarding, automatic deck joins or buoyancy. The demo omits the water to show the hulls.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, hull contacts, waterline, deck height and spacing, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
