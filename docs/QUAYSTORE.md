# Raised River Warehouse Foundations and Flood Bays · 0.1.0

[Contact sheet](../showcase/quaystore-v0.1.0-contact-sheet.png) · [Assembled bays](../previews/quaystore/quaystore-v0.1.0-preview.png) · [Catalog](../catalog/quaystore.json) · [Recipe](../source/quaystore.py)

## Foundry Classic · Waterways and seafaring

Use 3 m centers to assemble a floodplain store. Import the original CC0-1.0 GLBs with vertex colors in meters. The floor drains between plank edges. Each wall meets the underside of a [lifting gallery](HOISTBAY.md) at Y = 4 m.

| Module | Godot X | Y | Z |
| --- | --- | --- | --- |
| Trestle | −3, 0 and 3 | 0 | 0 |
| Drainage stage | −3, 0 and 3 | 0.96 | 0 |
| Scupper wall | −3 | 1.2 | 0 |
| Freight entrance | 0 | 1.2 | 0 |
| Shutter wall | 3 | 1.2 | 0 |
| Stair | 0 | 0 | 2.676 |
| Ice splitter | −3 | 0 | 1.883 |
| Barrier store | 3 | 1.2 | 1.151 |

All yaw angles are zero. Use the catalog's local collision boxes and allow a 150 mm step for each of the eight risers. The checked capsule route runs along the landing, through the portal, with a 1.58 m clear width. Implement your own step climbing if needed.

Hosted checks include Godot 4.8 stable, Blender 5.3.0 renders, component connectivity, twelve contacts and the three gallery seats. All pieces are static fantasy scenery. Water behavior and Roblox Studio are untested.
