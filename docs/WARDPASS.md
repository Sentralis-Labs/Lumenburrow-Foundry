# Infirmary Visitor Entrance and Transfer Hatches · 0.1.0

[Contact sheet](../showcase/wardpass-v0.1.0-contact-sheet.png) · [Assembled entrance](../previews/wardpass/wardpass-v0.1.0-preview.png) · [Catalog](../catalog/wardpass.json) · [Recipe](../source/wardpass.py)

## Foundry Classic · Public services and utilities

Use the 3 m grid and 125 mm deck of the [medieval infirmary hall](BALMWARD.md). Three wall bays meet at 2.951 m above the subfloor, ready for existing clerestories. An open pair of leaves separates the message grille from the turntable hatch.

Import the CC0-1.0 GLBs with meter units, +Y up and vertex colors. Use the following Godot positions with zero yaw.

| Piece | X | Y | Z |
| --- | --- | --- | --- |
| Inlaid path | −3, 0 and 3 | 0 | 0 |
| Grille | −3 | 0.125 | 0 |
| Visiting doors | 0 | 0.125 | 0 |
| Transfer drum | 3 | 0.125 | 0 |
| Canopy | 0 | 0.125 | 1.265 |
| Token board | −3.302 | 0.125 | 1.027 |
| Hour pennant | −1.968 | 0.125 | 1.115 |
| Cloak rack | 3.259 | 0.125 | 1.13 |

Keep the 1.44 m wide center passage open. Use the catalog’s local box centers and full sizes for static collisions. The transfer hatch, clock, doors and display objects are fixed fantasy scenery.

Blender 5.3.0 renders the visitor bays. Hosted checks cover eleven contacts, 2.16 m headroom, component connectivity, Godot 4.8 stable proxy centers and a capsule route through the entrance. Roblox Studio remains untested.
