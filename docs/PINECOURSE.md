# Treetop Obstacle Course · 0.1.0

<a name="pinecourse--010"></a>

[Contact sheet](../showcase/pinecourse-v0.1.0-contact-sheet.png) · [Demo](../previews/pinecourse/pinecourse-v0.1.0-preview.png) · [Catalog](../catalog/pinecourse.json) · [Recipe](../source/pinecourse.py)

Join every 4 m with ends at 0.411 m. The standing capsule tests clearance up to the barrel, without simulating jumps. Crawl center clearance was checked separately against geometry and collision boxes for a 0.4 m wide by 1.07 m tall profile. The barrel floor rises to 0.548 m.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
