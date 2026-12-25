# Medieval Fulling Mill · 0.1.0

[Contact sheet](../showcase/fulling-v0.1.0-contact-sheet.png) · [Demo](../previews/fulling/fulling-v0.1.0-preview.png) · [Catalog](../catalog/fulling.json) · [Recipe](../source/fulling.py)

## Classic · Cloth mill

Extract fulling-v0.1.0-demo.zip from the hosted artifact. Open project.godot in Godot 4.8 and run the scene. The race wheel completes a turn in four seconds. Two opposed eccentric cams raise the weighted heels, bringing the hammers down alternately on folded wet cloth. The controller solves the contact angle against the cam vertices. The wheel drive is scripted and does not simulate flowing water or fabric deformation.

The main bearing axis runs along X at height 1 m. Use the same stock twice at X = ±0.415. The resting layout shows both lowered. The demo sets the working pose from the shaft angle. Keep the moving meshes free of static colliders. [Finishing yard](TENTER.md) · [Companion pixel sprites](CLOTHYARD.md)

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
