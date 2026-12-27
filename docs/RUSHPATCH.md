# Fen Reeds and Sedge Beds · 0.1.0

[Contact sheet](../showcase/rushpatch-v0.1.0-contact-sheet.png) · [Demo](../previews/rushpatch/rushpatch-v0.1.0-preview.png) · [Catalog](../catalog/rushpatch.json) · [Recipe](../source/rushpatch.py)

## Foundry Classic · Plants and gardens

Seat the pivots on the peat bed and add water 0.24 m above them. The demo exposes the roots on a 3 m grid for inspection. Run the ribbon sedge parallel to shore, alternate tall tassels with the snapped winter reeds and use cotton tufts as pale landmarks.

Only the raised cascading sedge stool has collision. Scatter the seven decorative meshes away from paths that need clear sight lines. These are static plants with at most 300 triangles each.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
