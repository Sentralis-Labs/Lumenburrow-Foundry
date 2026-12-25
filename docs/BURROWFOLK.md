# Medieval Character Sprites · 0.1.0

<a name="burrowfolk--010"></a>

[Contact sheet](../showcase/burrowfolk-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/burrowfolk/burrowfolk-v0.1.0-showcase.png) · [Catalog](../catalog/burrowfolk.json)

Use the eight transparent 32 px illustrations individually or as one 256 × 32 atlas. Static front-facing villagers stand on a shared foot baseline. For a Godot Sprite2D with centered enabled set offset to (0, −14) to align the node to the feet. Each cell has a 16,30 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/burrowfolk.py) uses integer drawing commands. The atlas is excluded from the inventory count.
