# Modular Timber Buildings · 0.1.0

<a name="timbercross--village-house--010"></a>

[Modules](../showcase/timbercross-v0.1.0-contact-sheet.png) · [Assembly](../previews/timbercross/timbercross-v0.1.0-preview.png) · [Catalog](../catalog/timbercross.json)

The [editable layout](../source/timbercross.py) combines six original modules into a 4 × 4 m house. Use a 2 m grid with 90° rotations. In Godot the floor tile centers are (±1, 0, ±1). Place walls, windows and doorway at height 0.12 m along the perimeter. Snap the local left and right sockets one meter either side of each bay center. The opening faces +Z. Use two gables centered over the front and rear walls at 2.62 m. Roof panels span 2 m horizontally and rise 1 m toward +X. Rotate the opposite slope by 180°.

Catalog boxes cover walls, lintel, jambs and floor. Gables and roofs are visual geometry for a ground-level player. Use the collision dimensions in meters, vertex colors and an appropriate threshold step on the character controller. Godot 4.8 tests a capsule sweep at finished floor height through the doorway. It does not test step climbing. Blender 5.3.0 supplies the demo. The archive contains standalone CC0 GLBs and manifests.
