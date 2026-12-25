# Autumn Street Sprites · 0.1.0

<a name="autumngate--010"></a>

[Contact sheet](../showcase/autumngate-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/autumngate/autumngate-v0.1.0-showcase.png) · [Catalog](../catalog/autumngate.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Combine the ginkgo trees with curb fixtures, seat and rain basin. Use fan leaves along the footway. Use the (16,28) ground anchor. For centered Sprite2D nodes set offset to Vector2(0,-12). Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/autumngate.py) uses integer drawing commands. The atlas is excluded from the inventory count.
