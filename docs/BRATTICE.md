# Mine Ventilation and Brattices · 0.1.0

[Contact sheet](../showcase/brattice-v0.1.0-contact-sheet.png) · [Demo](../previews/brattice/brattice-v0.1.0-preview.png) · [Catalog](../catalog/brattice.json) · [Recipe](../source/brattice.py)

## Foundry Classic · Caves and mining

Arrange the folded canvas, linked louvers, rolled door and exhaust rotor on a 2 m grid along X. Each stopping is 2.8 m tall and meets its neighbors at X = ±1 m. The open crosscut leaves 1.32 m of width and 2.16 m of headroom.

Line up the bellmouth, flexible joint, angled takeoff and discharge box at the same 2 m spacing. Their twelve-sided collars meet 0.953 m above the floor. The demo splits the line between the flexible joint and the takeoff, keeping the crosscut accessible. The fan, shutters, hose sections and door are static props for a fictional mine.

Import the original CC0-1.0 GLBs with +Y up, vertex colors and ground pivots. Use meters and add each collision box from its catalog center and full size. The recipe lists X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth), then apply yaw about +Y.

Blender 5.3.0 renders the collection. Hosted checks compare mating sections. Godot 4.8 stable imports the models and tests the proxy centers and 0.6 m capsule path through the door. Roblox Studio is untested.
