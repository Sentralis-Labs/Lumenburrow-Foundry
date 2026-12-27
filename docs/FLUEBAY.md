# Bakehouse Chimneys and Hoods · 0.1.0

[Contact sheet](../showcase/fluebay-v0.1.0-contact-sheet.png) · [Assembled bays](../previews/fluebay/fluebay-v0.1.0-preview.png) · [Catalog](../catalog/fluebay.json) · [Recipe and sockets](../source/fluebay.py)

## Foundry Classic · Architecture and interiors

Build adjacent 2 m bays at X = −1 and +1 m with a shared floor and a 2.6 m wall top. Import the CC0-1.0 GLBs at one meter per unit in Godot with +Y up, +Z forward and vertex colors. Use Z = 0 and zero yaw for this layout.

| Height above floor | Left bay | Right bay |
| --- | --- | --- |
| 0 m | Grated hearth canopy | Suspended copper smoke bell |
| 1.8 m | Soot access hatch flue | Offset return duct |
| 2.6 m | Slate roof and firestop sleeve | Slate roof and firestop sleeve |
| 3.8 m | Pyramidal chimney shelter | Caged chimney pot |

Each roof covers 2 × 2 m. Its rear edge rises 1 m above the eave. Place the roof and sleeve at the **same origin** so the 480 mm shaft fits through the square aperture. Repeat the roof at 2 m X intervals. The canopy outlet is centered. The bell outlet and its matching duct inlet sit 240 mm to the right. The duct returns to center at the wall top. Either chimney cap fits both sleeves.

Read the local Godot socket coordinates from `sockets_m` in the recipe. The GLBs use ground pivots. Match the item IDs to the catalog for static collision box centers and full sizes. The roof proxies approximate the pitch around the opening. Leave the front aisle clear. These static game models have no simulated airflow or moving parts.

Blender 5.3.0 renders both stacks. Hosted tests check nine physical contacts, part connectivity, Godot 4.8 stable imports, collision proxies and approach clearance. Roblox Studio remains untested.
