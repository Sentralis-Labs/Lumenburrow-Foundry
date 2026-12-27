# Mountain Rockfall Cribs and Catchments · 0.1.0

[Contact sheet](../showcase/talusworks-v0.1.0-contact-sheet.png) · [Demo](../previews/talusworks/talusworks-v0.1.0-preview.png) · [Catalog](../catalog/talusworks.json) · [Recipe](../source/talusworks.py)

## Foundry Classic · Landscapes and trails

Set out fictional mountain obstacles on 3 m centers. The talus apron and boulder rake have full 3 m bases and collision widths for continuous repeats along X. Position the taller diamond mesh, cross-tied crib and terminal pier beside the lane. Keep the skim of snow on top.

Use the flared basket, fan chute and triangular prow at changes in terrain. The rocks, lattice and snow are static. Keep the player on the central trail and treat the debris as impassable scenery.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
