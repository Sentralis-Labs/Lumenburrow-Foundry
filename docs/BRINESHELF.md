# Tidal Sandstone Walkways · 0.1.0

[Contact sheet](../showcase/brineshelf-v0.1.0-contact-sheet.png) · [Demo](../previews/brineshelf/brineshelf-v0.1.0-preview.png) · [Catalog](../catalog/brineshelf.json) · [Recipe](../source/brineshelf.py)

## Foundry Classic · Caves and mining

Build a tide-cut path by setting ground pivots 4 m apart along X. The walk surface meets both ends at 0.72 m with 1.4 m of clear width. An inlet span carries the path above static surge water. Use the ribs, blade wall, honeycomb notches and mineral seep for recognizable turns in the route.

The branch junction adds a third exit at Godot Z = −2 m. Place the next bay 4 m along −Z and rotate it 90° about Y. The descent leads down the opposite side in three 0.18 m steps. Use a step-capable controller. Keep the player inside the central 1.4 m strip except at those branches. The scenic edges extend beyond the simplified floor collision.

Import these original CC0-1.0 GLBs in meters with vertex colors and +Y up. Create static boxes using local centers and full sizes from the catalog. Recipe placements map X, depth, elevation and yaw to (X, elevation, −depth) with yaw in degrees. No fluid simulation is included.

Blender 5.3.0 renders the arrangement. Hosted checks compare end profiles. Godot 4.8 stable tests proxy centers and sweeps a 0.6 m wide capsule along both through routes. Side routes and stair traversal need separate controller testing. Roblox Studio is untested.
