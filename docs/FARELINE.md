# Fare Review and Ticket Control · 0.1.0

[Contact sheet](../showcase/fareline-v0.1.0-contact-sheet.png) · [Demo](../previews/fareline/fareline-v0.1.0-preview.png) · [Catalog](../catalog/fareline.json) · [Recipe](../source/fareline.py)

## Foundry Classic · Roads and transportation

Place the fare zone diagram and card tester near the review desk. The comparison board, pass tray and refund drawers belong on the staff side. The appeal slot and expired ticket bin can stand beside the exit.

Use a 3 m grid for the demo layout. Fixtures have fixed poses and one central box each. All cards are blank and all diagrams are invented. No equipment processes real payments or personal details.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
