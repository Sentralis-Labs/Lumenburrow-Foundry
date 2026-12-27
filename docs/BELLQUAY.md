# Diving Bell Cargo Platform · 0.1.0

[Contact sheet](../showcase/bellquay-v0.1.0-contact-sheet.png) · [Assembled platform](../previews/bellquay/bellquay-v0.1.0-preview.png) · [Catalog](../catalog/bellquay.json) · [Recipe](../source/bellquay.py)

## Foundry Classic · Caves and mining

Build a 6 × 4 m dock from six 2 m squares. The open-bottom chamber sits on four ballast feet over the 1.1 m square well. Its roof yoke meets the suspended lift on the gantry. The adjacent turntable and roller bed share a 0.502 m rail height for the sealed freight capsule.

Import these CC0-1.0 GLBs in meters with ground pivots, vertex colors and +Y up. Use these Godot placements at zero yaw.

| Component | X | Y | Z |
| --- | --- | --- | --- |
| Diving well collar | −2 | 0 | −1 |
| Service chamber and gantry | −2 | 0.26 | −1 |
| Turntable | 0 | 0 | −1 |
| Receiver rollers | 2 | 0 | −1 |
| Freight capsule | 2 | 0.502 | −1 |
| Handling aprons | −2, 0, 2 | 0 | 1 |
| Signal arch | 0 | 0.26 | 1 |

Walk along the aprons at 0.26 m elevation. Add static collision proxies from the catalog using local centers and full sizes. The chamber is a solid obstacle in gameplay. The collar has an open center when used alone. Provide any moving lift, transfer, water and air effects separately.

Blender 5.3.0 renders the hosted previews. Checks cover twelve physical contacts, a 1.04 m wide aisle with 2.1 m headroom, component connectivity, Godot 4.8 stable imports, proxy centers and a capsule traversal. Roblox Studio remains untested.
