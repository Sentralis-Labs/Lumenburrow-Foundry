# Cue Lights and Backstage Communications · 0.1.0

[Contact sheet](../showcase/cuebox-v0.1.0-contact-sheet.png) · [Demo](../previews/cuebox/cuebox-v0.1.0-preview.png) · [Catalog](../catalog/cuebox.json) · [Recipe](../source/cuebox.py)

## Foundry Classic · Music and festivals

Place the lamp tower and arrow panel where actors can see them. Pair the intercom, headset stand, call switch, light relay and portable radio dock at the prompt corner. Set the hooded repeater behind the curtain.

The demo uses a 3 m grid with box proxies for the hardware. These are silent, static props. Bulbs and screens use matte colors and do not cast light. Add your own scene logic for cue changes.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
