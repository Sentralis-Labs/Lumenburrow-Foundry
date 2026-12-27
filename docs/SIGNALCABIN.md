# Signal Cabin Building Elements · 0.1.0

[Contact sheet](../showcase/signalcabin-v0.1.0-contact-sheet.png) · [Demo](../previews/signalcabin/signalcabin-v0.1.0-preview.png) · [Catalog](../catalog/signalcabin.json) · [Recipe](../source/signalcabin.py)

## Foundry Classic · Roads and transportation

Snap two 2.2 m panels along the length of one [Branchpin](BRANCHPIN.md) straight. Its rails have a 1.2 m center spacing, a 0.24 m top and a 4.4 m pitch. Use the straight midpoint as your cabin reference and keep the building outside the track corridor. The demo shows loose parts and leaves room along the track axis.

Stack the locking base, cable floor, 2.65 m wall row and roof at heights 0, 1.20, 1.38 and 4.03 m. Rotate the roof 90° around +Y so the ridge follows the tracks and repeat along X. The bay projects 0.49 m toward the platform. The doorway has a 1.4 m opening with separate jamb and header boxes. All other panels are solid scenery. The base recess is decorative.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
