# Cozy Courier Hat Badges · 0.1.0

[Contact sheet](../showcase/postpin-v0.1.0-contact-sheet.png) · [Demo](../previews/postpin/postpin-v0.1.0-preview.png) · [Catalog](../catalog/postpin.json) · [Recipe](../source/postpin.py)

## Foundry Cozy · Animals and characters

Display flat or rotate 90 degrees around Godot X and scale uniformly to 0.085 for a hat pin. The back sits on local Y zero before rotation.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.

## Courier fitting room

[See both couriers](../previews/dressing/courier-fitting-v0.1.0-preview.png) · [Godot project](../engines/dressing) · [Character guide](COURIERS.md)

Open project.godot in the courier-fitting-v0.1.0 artifact with Godot 4.8 stable and run the scene. H changes the hat badge, P changes the parcel decoration and C clears both slots. The two couriers show adjacent choices. The matching dressing room sprites are available separately.

To assemble the demo from source, copy the couriers, postpin and giftwrap folders from portable into engines/dressing/models. The script attaches each accessory to the head or parcel joint with offsets specific to each character. It replaces the previous child when switching items. Use these offsets with the original hats and loads only. No new character models or animation clips are needed.
