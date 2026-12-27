# Mine Shaft Access and Landings · 0.1.0

[Contact sheet](../showcase/shaftwalk-v0.1.0-contact-sheet.png) · [Assembled access route](../previews/shaftwalk/shaftwalk-v0.1.0-preview.png) · [Catalog](../catalog/shaftwalk.json) · [Recipe](../source/shaftwalk.py)

## Foundry Classic · Caves and mining

Connect two 2 m staging bays with a cross-braced walkway. Position the ladder at the notch. The recovery bench is on the opposite side of the warning arch. Import the CC0-1.0 GLBs with vertex colors, +Y up and meter units. Use the following center positions in Godot with zero yaw.

| Component | X | Y | Z |
| --- | --- | --- | --- |
| Landing trestles | −2 and 2 | 0 | 0 |
| Notched landing | −2 | 2.4 | 0 |
| Hooped ladder | −2 | 0 | 0 |
| Walkway span | 0 | 2.4 | 0 |
| Recovery landing | 2 | 2.4 | 0 |
| Warning arch | 0 | 2.6 | 0 |
| Lifeline davit | −2.78 | 2.6 | 0.459 |
| Rescue board | 2 | 0 | −0.504 |

The upper walk surface is 2.6 m high. Keep the path at Z = −0.36 m clear from the top of the ladder through the arch to the recovery bay. Apply static collision boxes using the catalog’s local centers and full sizes. The ladder and rescue gear are fixed scenery. Add climbing, player transitions and interactions in game code.

Blender 5.3.0 renders both the kit and assembly. Hosted checks cover seven contacts, upper and lower clearance, connected parts, Godot 4.8 stable proxy centers and a capsule crossing on the upper route. Roblox Studio remains untested.
