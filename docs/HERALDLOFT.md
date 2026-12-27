# Gothic Herald Galleries · 0.1.0

[Contact sheet](../showcase/heraldloft-v0.1.0-contact-sheet.png) · [Demo](../previews/heraldloft/heraldloft-v0.1.0-preview.png) · [Catalog](../catalog/heraldloft.json) · [Recipe](../source/heraldloft.py)

## Foundry Gothic · Architecture and interiors

Snap to a 3 m pitch along X. The central floor is 0.16 m above the pivot, with 1.10 m of clear width. Set the front edge toward the public square. Use the lectern, horn stands and scroll display for a proclamation. Add the standard rack, bell, drapes, crest and lantern bays along the same balcony.

These static modules need wall support when mounted above ground. The rear of each platform is open to the hall. Split collision keeps the gallery passable. Godot checks the approach between demo rows and the geometry check measures clearance through each module.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
