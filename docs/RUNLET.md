# Modular Street Drainage · 0.1.0

<a name="runlet--010"></a>

[Contact sheet](../showcase/runlet-v0.1.0-contact-sheet.png) · [Demo](../previews/runlet/runlet-v0.1.0-preview.png) · [Catalog](../catalog/runlet.json) · [Recipe](../source/runlet.py)

## Connecting curb modules

Snap centers 2 m apart on X at equal elevation and yaw. Each gutter has a 2 × 1 m bed, a water strip 0.684 m wide and a 0.2 m top edge. Sink it by 0.2 m for a flush curb. The hosted fit check verifies all four joints between the six modules in the demo. Keep the central aisle clear between rows.

These are static models. Water has no simulation and the hinge stays shut. Large proxies block entry through the portal and headwall. The grate uses one continuous support surface.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
