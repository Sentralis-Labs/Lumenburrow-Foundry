# Terracotta Roof Tiles · 0.1.0

<a name="russetrow--010"></a>

[Contact sheet](../showcase/russetrow-v0.1.0-contact-sheet.png) · [Godot roof demo](../previews/russetrow/russetrow-v0.1.0-showcase.png) · [Catalog](../catalog/russetrow.json) · [Recipe](../source/russetrow.py)

Use the 16 opaque 32 × 32 px tiles individually or from the 512 × 32 atlas. In Godot 4.8 use lossless import, nearest sampling, region clipping and no mipmaps. Set the grid to 32 px.

Use columns 0–2 for the ridge, 3–5 for middle courses and 6–8 for the gutter. In each group place the left cap, repeat the center to fit, then place the right cap. Repeat whole middle courses for taller roofs. Replace interior field cells with columns 9–15 for a dormer, chimney, vent, skylight, moss, hatch or weather vane.

The [Godot fixture](../engines/godot2d/russetrow.gd) checks 178 legal horizontal and vertical joins and assembles five roofs of different widths. Only the sixteen source tiles count toward inventory.
