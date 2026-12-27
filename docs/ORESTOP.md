# Mine Cage Loading and Arrest Fixtures · 0.1.0

[Contact sheet](../showcase/orestop-v0.1.0-contact-sheet.png) · [Demo](../previews/orestop/orestop-v0.1.0-preview.png) · [Catalog](../catalog/orestop.json) · [Recipe](../source/orestop.py)

## Foundry Classic · Caves and mining

Place the shaft cage at the center of the impact bed, 0.8 m above its floor pivot. The cage, hinged tongue and retention pawls use the [mine cart](IRONVEIN.md) gauge of 0.906 m. Their rail heads sit 0.271 m above their individual origins. For a transfer scene, align those origins at the same height with local X offsets of ±0.453 m for the rail centers.

The gallery shows the folding barrier and arrest wedges independently from the cage. Display the loader beside the tongue. The extended landing chair’s two pads reach 1.154 m above its pivot. Leave clearance for its taller rear lever.

These are static game props. The cage and closed barrier have solid obstacle proxies. Replace these with passage geometry before adding movement or boarding. Use original CC0 GLBs with +Y up, ground pivots and vertex colors. Proxy sizes are full lengths in meters. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth).

Blender 5.3.0 renders the parts and gallery. Hosted checks cover connected components, buffer height, rail gauge, Godot 4.8 stable imports, proxy centers and aisle clearance. Roblox Studio compatibility remains untested.
