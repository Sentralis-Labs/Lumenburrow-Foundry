# Pasture Drinking Stations · 0.1.0

[Contact sheet](../showcase/drinkpad-v0.1.0-contact-sheet.png) · [Demo](../previews/drinkpad/drinkpad-v0.1.0-preview.png) · [Catalog](../catalog/drinkpad.json) · [Recipe](../source/drinkpad.py)

## Classic · Farms and food production

Use the watering fixtures as stationary props beside a farm lane. The water levels and small moving parts are modeled in fixed positions. The shallow ramps and aprons are part of the solid fixtures. Attach game interactions separately.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
