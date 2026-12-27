# Waterworks Chain Lift Equipment · 0.1.0

[Contact sheet](../showcase/chainwater-v0.1.0-contact-sheet.png) · [Demo](../previews/chainwater/chainwater-v0.1.0-preview.png) · [Catalog](../catalog/chainwater.json) · [Recipe](../source/chainwater.py)

## Foundry Classic · Caves and mining

Connect the eight modules in the order below with floor pivots 2 m apart along X. The demo splits the line after the downcomer to show both rows from the service aisle. For one continuous 16 m line, use X = 1, 3, 5, 7, 9, 11, 13 and 15 at a common depth.

| ID suffix | Left height | Right height | Purpose |
| --- | --- | --- | --- |
| drive | — | 0.92 m | Capture the current with undershot paddles |
| transmission | 0.92 m | 2.82 m | Take power up to the lift head |
| elevator | 2.82 m | 2.45 m | Carry water up in pinned scoops |
| downcomer | 2.45 m | 0.72 m | Bring the outlet to pipe level |
| cushion | 0.72 m | 0.72 m | Show a pressure cushion chamber |
| loop | 0.72 m | 0.72 m | Span a pair of expansion shoes |
| branches | 0.72 m | 0.72 m | Branch off to three capped hose sockets |
| curtain | 0.72 m | — | End the line in six descending jets |

The recipe’s `ends` map records connector heights. In Godot the local centers are (−1, height, 0) and (1, height, 0). Gold shaft ends on the drive side are distinct from the wider bronze pipe ends on the delivery side. The three inline 0.72 m modules are interchangeable. Leave 3.2 m of height for the upper drive.

Use the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Attach the catalog boxes at their listed centers using full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) and apply yaw about +Y in degrees. All paddle, chain, belt and water geometry is static. Add motion and fluid behavior separately.

Hosted checks compare all twelve vertices at each of the seven seams. Blender 5.3.0 renders the layout. Godot 4.8 stable imports all models and checks proxy centers and the 0.6 m wide capsule route at Z = 0. Roblox Studio is untested.
