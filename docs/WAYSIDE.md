# Wayside Rest · collection brief

A roadside stop adjoining the Cinderfair market. Reuse the market's flat-shaded timber, charcoal iron, teal trim and brass palette. Aim for a readable silhouette at 10 m. New assets sit on the same ground plane with +Y up and +Z facing the road. Keep static colliders separate from render geometry.

| Stable ID | Purpose and shape | Dimensions in meters | Budget | Collision |
| --- | --- | --- | --- | --- |
| wayside.hitching-rail | Two strapped posts, crossbar and tie rings | 2 × 1.1 × 0.25 | 480 tris | Rail barrier, end sockets at ±1 m |
| wayside.direction-post | Contrasting arrow boards with distinct lengths | 1.4 × 2.4 × 0.24 | 420 tris | Post only, keep walking path clear |
| wayside.water-trough | Stone basin with a recessed water surface and shingled shelter | 2.4 × 2.5 × 1.2 | 1450 tris | Basin, supports and overhead cover |

The demo uses a 2 m clear path. Set the trough on one side, the rail opposite and the sign at the approach. Reference cinderfair.bench, cinderfair.lantern and cinderfair.fir by ID only in the scene. No copied masters or dependencies for standalone props.

Review front, rear and player-height views. Test paired rails for gaps, feet at ground level, water below rim, post collision and capsule travel down the path. Require editable sources, generated GLBs, provenance, full catalog entries, CC0 eligibility under the existing project policy, a contact sheet, demo, package manifest and passing hosted evidence before marking complete. Do not change the existing licensing terms without authorization.
