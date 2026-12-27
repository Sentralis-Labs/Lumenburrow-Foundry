# Reel Storage and Film Inspection · 0.1.0

[Contact sheet](../showcase/filmstore-v0.1.0-contact-sheet.png) · [Demo](../previews/filmstore/filmstore-v0.1.0-preview.png) · [Catalog](../catalog/filmstore.json) · [Recipe](../source/filmstore.py)

## Foundry Classic · Public services and utilities

Arrange the paired can rack, return chute, indexed film sleeves and transport trunk near storage. Reserve the other side of the demo for the wind bench, loupe, splice rail and edge viewer.

The demo spaces the stationary fixtures on a 3 m grid. Each has a central box for collision. All markers are abstract, the film and labels carry no content, and moving the reels requires separate controls.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
