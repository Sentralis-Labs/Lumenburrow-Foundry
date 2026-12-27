# Cheese Wrapping and Labeling Stations · 0.1.0

[Contact sheet](../showcase/wraproom-v0.1.0-contact-sheet.png) · [Demo](../previews/wraproom/wraproom-v0.1.0-preview.png) · [Catalog](../catalog/wraproom.json) · [Recipe](../source/wraproom.py)

## Foundry Classic · Farms and food production

The demo separates paper and cord handling from marking and packing. The first row covers roll dispensing, cloth folding, cord winding and tying. Place the sealing tools, band stack, date blocks and parcel board along the second row.

Allow a 3 m bay per workstation. Rollers, labels and tied parcels form part of the scenery. Each fixture has one central collision box and a ground pivot.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
