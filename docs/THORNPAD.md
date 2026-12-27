# Dry Forest Thorny Succulents · 0.1.0

[Contact sheet](../showcase/thornpad-v0.1.0-contact-sheet.png) · [Demo](../previews/thornpad/thornpad-v0.1.0-preview.png) · [Catalog](../catalog/thornpad.json) · [Recipe](../source/thornpad.py)

## Foundry Classic · Plants and gardens

Build a dry forest understory around the swollen crown trunk, triangular fork and fan of ridged leaves. The twin cushions, low creeping chain and small lantern shrub are decorative ground cover with no collider. Scatter these around the five larger plants, which use a simple static box each.

Each fictional succulent is one connected mesh of at most 300 triangles. The demo uses 1.86 m spacing and a clear central path. Use the foliage as static scenery. Any contact damage or movement needs separate game logic.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
