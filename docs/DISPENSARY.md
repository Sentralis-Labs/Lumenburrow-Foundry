# Hospital Pharmacy Fixtures · 0.1.0

[Contact sheet](../showcase/dispensary-v0.1.0-contact-sheet.png) · [Demo](../previews/dispensary/dispensary-v0.1.0-preview.png) · [Catalog](../catalog/dispensary.json) · [Recipe](../source/dispensary.py)

## Foundry Classic · Public services and utilities

Arrange the prescription cubbies and cold storage along the back wall. Keep the supply cart and return kiosk accessible from the aisle. Use the scale and lever filler as bench props. The [hospital reception area](BLUEWING.md) shares this teal, ivory and orange palette.

These are static game props. The carousel, drawers, levers and wheels are fixed. The demo displays the eight objects separately at ground level. Import the original CC0-1.0 GLBs with +Y up, meter units, ground pivots and vertex colors. Apply the catalog boxes as separate static collision proxies. The recipe layout uses X, depth, elevation and yaw in degrees. For Godot, place each model at (X, elevation, −depth).

Hosted Blender 5.3.0 renders the previews. Godot 4.8 stable checks model dimensions, proxy centers and a capsule route between the rows. Roblox Studio compatibility remains unverified.
