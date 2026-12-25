# Library Reading Gallery · 0.1.0

<a name="codexmere--010"></a>

[Contact sheet](../showcase/codexmere-v0.1.0-contact-sheet.png) · [Demo](../previews/codexmere/codexmere-v0.1.0-preview.png) · [Catalog](../catalog/codexmere.json) · [Recipe](../source/codexmere.py)

Connect the 1.8 m landing to the 3 m gallery with decks at 1.5 m. The stair has ten 15 cm rises with 29.5 cm runs. The hosted geometry check samples each tread and both landings. The Godot capsule tests the upper aisle. For a player controller configure step handling separately. Against a wall the open rear and far edges can meet additional bays. The gallery uses solid collision below the deck.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.
