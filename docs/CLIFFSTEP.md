# Cliffside Stair Runs · 0.1.0

[Contact sheet](../showcase/cliffstep-v0.1.0-contact-sheet.png) · [Demo](../previews/cliffstep/cliffstep-v0.1.0-preview.png) · [Catalog](../catalog/cliffstep.json) · [Recipe](../source/cliffstep.py)

## Foundry Classic · Landscapes and trails

Climb from the left on the lantern or picket flight. Pass a pair of bell and snow staff landings or stop by a bench and cairn. Return to grade on the rope or slate steps. Each stair has eight 375 mm deep treads rising 150 mm each. Allow that step height in your controller. The hosted sweep tests only level travel between the two front landings. Stair tests compare mesh and collision box heights independently.

Center each piece on a 3 m grid. Travel along X, leaving a 1.6 m lane and at least 2.2 m of headroom. The level deck stands 1.2 m above the pivot. These are static props for fictional game scenes.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, deck and clearance samples, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
