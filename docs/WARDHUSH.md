# Infirmary Quiet Rooms and Isolation Bays · 0.1.0

[Contact sheet](../showcase/wardhush-v0.1.0-contact-sheet.png) · [Assembled annex](../previews/wardhush/wardhush-v0.1.0-preview.png) · [Catalog](../catalog/wardhush.json) · [Recipe](../source/wardhush.py)

## Foundry Classic · Public services and utilities

The annex fits the [medieval infirmary](BALMWARD.md) grid. Set three 3 m floor tiles side by side. The tall shaded light, closed observation door and shuttered window form the rear wall. The padded returns project toward the front gallery, leaving 0.96 m clear for passage.

Import the original CC0-1.0 GLBs in meters with vertex colors and +Y up. Use these Godot placements at zero yaw.

| Component | X | Y | Z |
| --- | --- | --- | --- |
| Woven floor | −3, 0 and 3 | 0 | 0 |
| High louvers | −3 | 0.125 | −1.315 |
| Closed door | 0 | 0.125 | −1.315 |
| Shuttered window | 3 | 0.125 | −1.315 |
| Padded returns | −1.5 and 1.5 | 0.125 | −0.32 |
| Brass valance | 0 | 2.951 | −1.315 |
| Request paddles | −2.803 | 0.125 | −0.345 |
| Message easel | 2.944 | 0.125 | −0.206 |

Add static proxy boxes using the catalog’s centers and full sizes. These fixed fantasy props have no working doors, sound isolation or clinical function.

Hosted Blender 5.3.0 renders the room and individual models. Tests cover fourteen contacts, three compatible wall tops, part connectivity, Godot 4.8 stable proxy centers and a capsule crossing along the gallery. Roblox Studio remains untested.
