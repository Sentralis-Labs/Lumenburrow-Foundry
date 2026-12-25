# Roadside Rest Stop · 0.1.0

<a name="wayside-rest--010"></a>

A roadside stop adjoining the Medieval Market Props market. Reuse the market's flat-shaded timber, charcoal iron, teal trim and brass palette. Aim for a readable silhouette at 10 m. New assets sit on the same ground plane with +Y up and +Z facing the road. Keep static colliders separate from render geometry.

| Stable ID | Purpose and shape | Dimensions in meters | Budget | Collision |
| --- | --- | --- | --- | --- |
| wayside.hitching-rail | Two strapped posts, crossbar and tie rings | 2 × 1.1 × 0.231 | 480 tris | Rail barrier, end sockets at ±1 m |
| wayside.direction-post | Contrasting arrow boards with distinct lengths | 1.4 × 2.4 × 0.25 | 420 tris | Post only, keep walking path clear |
| wayside.water-trough | Stone basin with a recessed water surface and shingled shelter | 2.4 × 2.5 × 1.2 | 1450 tris | Basin, supports and overhead cover |

The demo uses a 2 m clear path. Set the trough on one side, the rail opposite and the sign at the approach. Reference cinderfair.bench, cinderfair.lantern and cinderfair.fir by ID only in the scene. No copied masters or dependencies for standalone props.

The hosted workflow checks the water height and rail span from exported geometry. Godot 4.8 measures the imported bounds, verifies proxy centers and sockets, sweeps a 1.8 m capsule along three lines and tests contact at each prop. The demo reuses the Medieval Market Props props only in Blender. Standalone GLBs need the catalog boxes added by the consumer. No Studio test is claimed.
