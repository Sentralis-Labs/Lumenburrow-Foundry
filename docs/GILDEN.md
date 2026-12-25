# Modular Shop Facades · 0.1.0

<a name="gilden--010"></a>

[Contact sheet](../showcase/gilden-v0.1.0-contact-sheet.png) · [Demo](../previews/gilden/gilden-v0.1.0-preview.png) · [Catalog](../catalog/gilden.json) · [Recipe](../source/gilden.py)

Snap modules at 2 m horizontal intervals. Ground pieces face the street and upper fronts start at 2.5 m. Center a stall under the oriel, the inset closed door under the jetty and the arcade under the dormer. The arcade has a walkable central lane. The upper pieces are decorative without interior collision. These street fronts need returns and backs for a complete building. Use timbercross.wall and timbercross.window for returns, timbercross.floor for interior flooring, and timbercross.doorway in place of the closed entry for an accessible building.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
