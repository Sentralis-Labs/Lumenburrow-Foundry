# Canal and Towboat Sprites · 0.1.0

<a name="canalwick--010"></a>

[Contact sheet](../showcase/canalwick-v0.1.0-contact-sheet.png) · [Native and 4×](../previews/canalwick/canalwick-v0.1.0-showcase.png) · [Catalog](../catalog/canalwick.json)

Use the 16 transparent 32 px illustrations individually or as one 512 × 32 atlas. Place these overhead map elements around a canal lock. The centered anchor suits rotations of the deck, gate and cleat. Bridges and moving parts are static poses. Each cell has a 16,16 anchor. Inspect the region field for exact offsets.

Godot 4.8 settings are nearest sampling, region clipping, lossless import and no mipmaps. The hosted fixture compares source pixels with imported regions and checks nearest scale against the native render on two background colors. The [source](../source/canalwick.py) uses integer drawing commands. The atlas is excluded from the inventory count.
