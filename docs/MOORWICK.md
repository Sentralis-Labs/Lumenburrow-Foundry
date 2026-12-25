# Peat Harvest Sprites · 0.1.0

<a name="moorwick--010"></a>

[Contact sheet](../showcase/moorwick-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/moorwick/moorwick-v0.1.0-showcase.png) · [Catalog](../catalog/moorwick.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Use the ground pivot at (16, 28) with nearest-neighbor filtering. Match the cutter and carrier with the spade, barrow and creel. Use the ditch as an illustration with the same pivot as the other sprites. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/moorwick.py) uses integer drawing commands. The atlas is excluded from the inventory count.

## Working crew

[Godot frame capture](../previews/moorwick/moorwick-crew-v0.1.0-showcase.png) · [Animation atlas](../portable/moorwick/crew.png)

Slice crew.png into eight columns and three rows of 32 px cells. Read left to right. Use the cutter stroke at 8 fps, the carrier lift at 8 fps and the loaded stride at 10 fps. The lift is a repeating effort cycle. Trigger it once for a pickup and switch to the loaded stride when the game changes the inventory. Keep the same (16, 28) anchor and move the character separately. These rows belong to the existing cutter and carrier. The full collection ZIP includes the crew atlas.
