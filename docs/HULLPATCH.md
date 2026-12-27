# Hull Maintenance Pontoons · 0.1.0

[Contact sheet](../showcase/hullpatch-v0.1.0-contact-sheet.png) · [Demo](../previews/hullpatch/hullpatch-v0.1.0-preview.png) · [Catalog](../catalog/hullpatch.json) · [Recipe](../source/hullpatch.py)

## Foundry Classic · Waterways and seafaring

Align the padded contact side with the hull. Use the survey arms and marking rod to show alignment. The adjustable seat, ladder, hanging stage and work lamps suit different levels of the hull. Place the roller dock at the entry.

Use a water surface 0.32 m above the underside pivot and place modules at 4 m intervals along X. Their maximum depth is 3 m. End faces meet at a 1.4 m wide path 0.80 m above the pivot. The demo checks this path with a Godot capsule.

These are fixed poses with boxes for the walking strip and the equipment. The raised steps and ladder are decorative. Supply controller logic and additional collision for climbing, buoyancy or operating machinery.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
