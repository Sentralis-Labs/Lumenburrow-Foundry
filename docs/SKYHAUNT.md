# Dungeon Spirit Animations · 0.1.0

[Contact sheet](../showcase/skyhaunt-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/skyhaunt/skyhaunt-v0.1.0-showcase.png) · [Catalog](../catalog/skyhaunt.json)

Each of the 16 characters has eight distinct frames. The [animation sheet](../portable/skyhaunt/haunt.png) is 256 × 512 pixels. Each row is a separate loop with eight 32 × 32 cells at 8 fps. Read rows from top to bottom in contact sheet order. The 512 × 32 atlas holds the first frame of each row. Only characters count toward the inventory.

## Godot 4.8

Use lossless import, nearest filtering and no mipmaps. In AnimatedSprite2D, slice the animation sheet into eight columns and sixteen rows. Select one row in order. Enable looping and set the offset to Vector2(0, -12) for a centered sprite with pivot (16, 28). The catalog gives each row in animations.haunt.region.

The [playback test](../engines/pixel/skyhaunt/haunt.gd) checks the loop signal on all 16 actors and compares all 128 [rendered frames](../previews/skyhaunt/skyhaunt-haunt-v0.1.0-showcase.png) against the source. The [recipe](../source/skyhaunt.py) also checks frame bounds, distinctness and agreement with the stills.
