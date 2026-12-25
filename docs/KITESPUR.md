# Wind Pump and Cistern · 0.1.0

<a name="kitespur--010"></a>

[Contact sheet](../showcase/kitespur-v0.1.0-contact-sheet.png) · [Demo](../previews/kitespur/kitespur-v0.1.0-preview.png) · [Catalog](../catalog/kitespur.json) · [Recipe](../source/kitespur.py)

Place the pump on the 0.459 m pad. Set the rotor origin 1.249 m in front of the pump and 2.833 m above its feet. For animation parent the rotor to a hub 1.66 m above its ground pivot, then rotate the hub about local Godot Z. The stationary example checks the swept radius and axle height. The blades have no collision. Gears are decorative and the inspection deck is freestanding.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
