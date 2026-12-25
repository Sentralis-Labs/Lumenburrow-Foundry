# Rain Garden Walkway · 0.1.0

<a name="sedgeway--010"></a>

[Contact sheet](../showcase/sedgeway-v0.1.0-contact-sheet.png) · [Demo](../previews/sedgeway/sedgeway-v0.1.0-preview.png) · [Catalog](../catalog/sedgeway.json) · [Recipe](../source/sedgeway.py)

## Raised walkway

Place three path sections at X = −2, 0 and 2 m, with the rails on the −Z side and the supports at ground level. Walkable width is 1.324 m before the rail. The deck proxy reaches 0.606 m above the ground. The Godot demo sweeps a capsule across both seams at deck height. It does not test climbing up from the ground.

Keep the planted shelf and cascade outside the aisle. The plants, gauge and logs use simplified movement boxes. Use the painted water as static decoration.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
