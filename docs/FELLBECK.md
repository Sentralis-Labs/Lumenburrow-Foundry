# Livestock and Field Shelter · 0.1.0

<a name="fellbeck--010"></a>

[Contact sheet](../showcase/fellbeck-v0.1.0-contact-sheet.png) · [Demo](../previews/fellbeck/fellbeck-v0.1.0-preview.png) · [Catalog](../catalog/fellbeck.json) · [Recipe](../source/fellbeck.py)

Static scenery only. The ram, ewe and collie have four grounded feet, no rig and one coarse body proxy each. The byre is livestock scale with a low lintel. The tested player path goes beside it. Use the animal category to find the three poses. The geometry validator allows 1,100 triangles for an animal, including the ram’s curled horns. The shared exporter accepts per-model categories and retains the collection fallback for existing packs.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
