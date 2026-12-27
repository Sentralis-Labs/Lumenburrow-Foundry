# Microfilm Readers and Copy Equipment · 0.1.0

[Contact sheet](../showcase/filmreader-v0.1.0-contact-sheet.png) · [Demo](../previews/filmreader/filmreader-v0.1.0-preview.png) · [Catalog](../catalog/filmreader.json) · [Recipe](../source/filmreader.py)

## Foundry Classic · Public services and utilities

Group the reel viewer and fiche reader near the print return tray. Arrange the magnifier turret, feed gate, exposure mask and copy transport on the staff side. The viewing hood is a separate enclosed station.

Allow 3 m intervals for the demo. Hardware is stationary with one box proxy per unit. Screens, paper and film are blank game props with no working optics or data.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
