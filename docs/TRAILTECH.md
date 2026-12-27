# Voxel Trail Survey Instruments · 0.1.0

[Contact sheet](../showcase/trailtech-v0.1.0-contact-sheet.png) · [Demo](../previews/trailtech/trailtech-v0.1.0-preview.png) · [Catalog](../catalog/trailtech.json) · [Recipe](../source/trailtech.py)

## Foundry Voxel · Landscapes and trails

The survey party uses the sight, range target and staff to mark a route. Stage the stepped terrain table, bearing dial, wind mast, slope indicator and map printer beside the survey shelter.

Every mesh corner lies on a 0.125 m grid. Use 3 m centers. Set instruments on the completed floor, 0.25 m above a two-cell base, or directly on terrain. These are static decorative units. The proxies reserve space around each instrument.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
