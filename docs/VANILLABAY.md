# Vanilla Orchid Supports and Tools · 0.1.0

[Contact sheet](../showcase/vanillabay-v0.1.0-contact-sheet.png) · [Demo](../previews/vanillabay/vanillabay-v0.1.0-preview.png) · [Catalog](../catalog/vanillabay.json) · [Recipe](../source/vanillabay.py)

## Foundry Classic · Farms and food production

Build a vanilla grove with a flowering coir post, a returning vine with hanging pods, a sloped ladder with exposed roots and a hand windlass with three tie loops. The example places a tally bench opposite the supports, leaving the aisle open between rows.

### Set up the pollination station

The bench top is 0.948 m above the floor. In Godot, place the picks at local (−0.793, 0.948, 0.106), the inspection lens at (−0.034, 0.948, 0.104) and the blossom cradle at (0.694, 0.948, 0.095). Leave room for the tally beads at the back. These three tabletop props have no blocking collision. The tools and supports are static scenery.

Use the original CC0 GLBs in meters with +Y up, ground pivots and vertex colors. Each static proxy uses a local center and full size. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Blender 5.3.0 renders the grove and individual models. Hosted checks verify tabletop placement, connected components, Godot 4.8 stable imports, proxy centers and capsule clearance. Roblox Studio compatibility remains untested.
