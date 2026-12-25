# Cottage Furniture and Hearth · 0.1.0

<a name="oakrest--cottage-interior--010"></a>

[Sheet](../showcase/oakrest-v0.1.0-contact-sheet.png) · [Scene](../previews/oakrest/oakrest-v0.1.0-preview.png) · [Catalog](../catalog/oakrest.json)

Six static props use honey oak, berry linen, charcoal iron and teal bindings. Each GLB uses one vertex-color material. Import at one meter per unit with +Y up and +Z forward. Place the ground pivot at floor level. Use the local box centers and full sizes from collision_boxes_m for Godot StaticBody3D nodes. The hearth flame is decorative. The chest and bookcase do not open.

The editable [recipe](../source/oakrest.py) includes a furnished arrangement in Z-up coordinates. Convert (x,y,z) to (x,z,-y) and rotate around +Y by the fourth value in degrees. The 0.6 m wide player approach passes the right edge of the table toward the hearth. Collision checks cover simple proxies and this approach. They do not model seated poses or measure Studio compatibility.

Hosted Blender 5.3.0 renders the six previews and furnished demo. Godot 4.8 stable verifies import, vertex colors, dimensions, proxy queries and clearance. The collection workflow builds the versioned CC0 model ZIP and checksum. MIT covers the recipe code.
