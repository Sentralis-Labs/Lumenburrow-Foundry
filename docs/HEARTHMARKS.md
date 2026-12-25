# Medieval Trade Sign Icons · 0.1.0

<a name="hearthmarks--village-trades--010"></a>

[Sheet](../showcase/hearthmarks-v0.1.0-contact-sheet.png) · [Godot views](../previews/hearthmarks/hearthmarks-v0.1.0-showcase.png) · [Catalog](../catalog/hearthmarks.json)

Use the 32 px PNG signs at shop entrances or in a trade menu. Charcoal contours, cream highlights, amber trim and teal shadows connect the signs to Wayfinding. The 256 × 32 atlas has eight adjacent cells. From left to right they represent the baker, tailor, potter, herbalist, scribe, fisher, beekeeper and miller. The atlas is derived and adds no extra inventory ID.

In Godot 4.8 use lossless import, nearest filtering, no mipmaps and integer scaling. Use the catalog region on a Sprite2D with region clipping enabled and center at (16,16) in the cell. The hosted demo compares the original visible pixels and alpha with the imported cells, then verifies every 4× block against its native-scale counterpart on two backgrounds. The versioned pack includes the atlas and individual signs. The recipe is MIT and the illustrations are CC0-1.0.
