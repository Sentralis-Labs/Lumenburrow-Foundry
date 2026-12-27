# Realism Modular Kit Lockers · 0.1.0

[Contact sheet](../showcase/kitlocker-v0.1.0-contact-sheet.png) · [Demo](../previews/kitlocker/kitlocker-v0.1.0-preview.png) · [Catalog](../catalog/kitlocker.json) · [Recipe](../source/kitlocker.py)

## Foundry Realism · Architecture and interiors

Space cabinets at 1.2 m centers along X. The shell spans 1.19 m to preserve a 10 mm seam between adjacent units. Align finished floor pivots and keep at least 0.5 m clear in front of projecting trays and seats.

Set the personal storage bank beside the entry, the drying cabinet near wet gear and the drawers at the issue counter. Door gaps, scan panels, rails, seals and vents are modeled details. Drawers and doors hold fixed poses. Each unit has one collision volume covering its footprint.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
