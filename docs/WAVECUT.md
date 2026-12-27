# Wave-Cut Cave Passages · 0.1.0

[Contact sheet](../showcase/wavecut-v0.1.0-contact-sheet.png) · [Demo](../previews/wavecut/wavecut-v0.1.0-preview.png) · [Catalog](../catalog/wavecut.json) · [Recipe](../source/wavecut.py)

## Foundry Classic · Caves and mining

Connect the twin rib tunnel to the three way cleft, then open the route through the sea windows and broken roof. The second row demonstrates the sawtooth fins, seep, sheltered niche and open cliff. Water and foliage are static scenery.

Use 4 m spacing on X. The common dry lane is 1.4 m wide with at least 2.1 m headroom above the 0.72 m walk surface. Match local Godot sockets (±2, 0.72, 0). The cleft also has an exit at (0, 0.72, −2). Rotate a straight module by 90 degrees to join it.

Import the original CC0 GLBs at meter scale with +Y up, ground pivots and vertex colors. Use each proxy’s local center and full size for static collision. The boxes approximate the formations for the marked route. The recipe gives author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Blender 5.3.0 renders the individual modules and two-row assembly. Hosted checks cover connected parts, lane geometry, collision envelopes, six seams, Godot 4.8 stable imports, proxy centers and a capsule sweep along the first row. Roblox Studio compatibility remains untested.
