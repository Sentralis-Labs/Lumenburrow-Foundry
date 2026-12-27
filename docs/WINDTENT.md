# Painted Guest Tents and Windbreaks · 0.1.0

[Contact sheet](../showcase/windtent-v0.1.0-contact-sheet.png) · [Demo](../previews/windtent/windtent-v0.1.0-preview.png) · [Catalog](../catalog/windtent.json) · [Recipe](../source/windtent.py)

## Foundry Painted · Architecture and interiors

Space tents and baffles in 3 m bays. Center the shelter on the raised 0.12 m plaza or set directly on the terrain. These tent interiors are decorative with solid obstacle proxies. Maintain the walkway between rows.

Set props at 3 m intervals along X with 3.6 m between rows. The demonstration leaves a clear path of at least 1.54 m. These are fictional, static caravan props.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
