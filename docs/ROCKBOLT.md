# Rock Support and Convergence Monitors · 0.1.0

[Contact sheet](../showcase/rockbolt-v0.1.0-contact-sheet.png) · [Assembled survey gallery](../previews/rockbolt/rockbolt-v0.1.0-preview.png) · [Catalog](../catalog/rockbolt.json) · [Recipe](../source/rockbolt.py)

## Foundry Classic · Caves and mining

Place two 4 m steel ribs on 4 m centers. The longitudinal tie fits the 3.8 m gap between the inner bearing faces. Two timber lagging sections close the back. A telescoping prop meets the underside of the tie next to a hanging three-strand indicator.

Import the CC0-1.0 GLBs in meters with +Y up and vertex colors. Use these Godot positions at zero yaw.

| Component | X | Y | Z |
| --- | --- | --- | --- |
| Gallery ribs | −2 and 2 | 0 | 0 |
| Lagging sections | −1 and 1 | 0 | −1.52 |
| Roof tie | 0 | 2.6 | −0.887 |
| Pressure jack | 0.926 | 0 | −0.887 |
| Crack plates | −1 | 0.477 | −1.312 |
| Roof indicator | −0.214 | 1.4 | −0.887 |
| Optical survey head | 1.197 | 0 | 1.218 |
| Pendulum frame | −1.115 | 0 | 1.249 |

Leave the central route along X clear. Apply the static collision boxes using catalog centers and full sizes. The indicators, measurement markings and support loads are illustrative game props. All moving parts are fixed.

Hosted Blender 5.3.0 renders the kit and assembled gallery. Tests cover eight contacts, passage clearance, part connectivity, Godot 4.8 stable proxy centers and a capsule traversal. Roblox Studio remains untested.
