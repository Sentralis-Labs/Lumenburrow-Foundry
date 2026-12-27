# Library Folio Transport · 0.1.0

[Contact sheet](../showcase/pagehoist-v0.1.0-contact-sheet.png) · [Demo](../previews/pagehoist/pagehoist-v0.1.0-preview.png) · [Catalog](../catalog/pagehoist.json) · [Recipe](../source/pagehoist.py)

## Foundry Classic · Fantasy and magic

Arrange a book delivery puzzle around two rows of dark oak and brass machinery. The carousel displays ascending book pads, the crystal cradle holds three volumes and the tube exposes a sealed capsule. The hanging tongs show a parcel in transit. The return chute ends at an occupied stop. The fork is extended, the satchel is perched with its wings open and a book rests on the spring buffer.

For a game sequence, let readers summon a shipment with the carousel, release the satchel and catch its cargo with the spring buffer. The props are fixed poses. Books and machinery share a mesh. Split moving parts in the recipe and add controls, timing and collision updates in the game. Allow 3.32 m of vertical space for this arrangement.

Import the original CC0-1.0 GLBs in meters with +Y up, ground pivots and vertex colors. Use the catalog's simplified static boxes with local centers and full sizes. Convert (X, depth, elevation, yaw) to (X, elevation, −depth) with yaw in degrees around +Y. Blender 5.3.0 renders the collection. Godot 4.8 stable tests imports, proxy centers and the central aisle. No Roblox Studio test is claimed.
