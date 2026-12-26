# Fantasy Guild Walk Cycles · 0.1.0

[Contact sheet](../showcase/moonwork-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/moonwork/moonwork-v0.1.0-showcase.png) · [Catalog](../catalog/moonwork.json)

Each of the 16 characters has eight distinct frames. The [animation sheet](../portable/moonwork/stride.png) is 256 × 512 pixels. Each row is a separate loop with eight 32 × 32 cells at 8 fps. Read rows from top to bottom in contact sheet order. The 512 × 32 atlas holds the first frame of each row. Only characters count toward the inventory.

## Godot 4.8

Use lossless import, nearest filtering and no mipmaps. In AnimatedSprite2D, slice the animation sheet into eight columns and sixteen rows. Select one row in order. Enable looping and set the offset to Vector2(0, -12) for a centered sprite with pivot (16, 28). The catalog gives each row in animations.stride.region.

The [playback test](../engines/pixel/moonwork/stride.gd) checks the loop signal on all 16 actors and compares all 128 [rendered frames](../previews/moonwork/moonwork-stride-v0.1.0-showcase.png) against the source. The [recipe](../source/moonwork.py) also checks frame bounds, distinctness and agreement with the stills.
