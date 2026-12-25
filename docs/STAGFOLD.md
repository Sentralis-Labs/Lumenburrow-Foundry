# Alpine Trail and Overlook · 0.1.0

<a name="stagfold--010"></a>

[Contact sheet](../showcase/stagfold-v0.1.0-contact-sheet.png) · [Demo](../previews/stagfold/stagfold-v0.1.0-preview.png) · [Catalog](../catalog/stagfold.json) · [Recipe](../source/stagfold.py)

Run two 3 m inclines in opposite directions. Place the upper incline on the 60 cm bed so it meets the lookout at 1.2 m. Each ramp uses twelve contact boxes with 5 cm rises. Keep the rail on the outer edge. The Godot capsule crosses the hairpin, with a separate test for ramp geometry and step alignment.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
