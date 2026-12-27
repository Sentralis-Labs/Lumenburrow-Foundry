# Voxel Portable Shelter Equipment · 0.1.0

[Contact sheet](../showcase/tentpack-v0.1.0-contact-sheet.png) · [Demo](../previews/tentpack/tentpack-v0.1.0-preview.png) · [Catalog](../catalog/tentpack.json) · [Recipe](../source/tentpack.py)

## Foundry Voxel · Landscapes and trails

Line up the packed fly, pole quiver, peg pouch, guy reel and bed roll by the supply trail. Place the raised bivouac, folding screen and fly shade in the next row to show the deployed camp.

All corners snap to 0.125 m cells. Place gear at ground height or on a two-cell platform. The 3 m demo spacing leaves room to inspect the shapes. Treat these as solid scenery. The small shelter and shade represent display props with no player passage.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
