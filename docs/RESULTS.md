# Pilot report · 2026-12-16

Windows, Python 3.12.10, Blender 5.3.0 (02f0899d78e3), Godot 4.8.stable.official.6b1d9928d.

- Twelve GLBs, 4,458 triangles across the unique models. Regeneration matched. Checked container structure, dimensions, pivots, face normals, finite attributes, UV triangle area, material settings, budgets, preview dimensions and PNG checksums.
- Blender imported the GLBs and produced twelve individual renders plus the assembled market. Visual review led to fixes for coplanar trim, a floating bench, jug handle continuity and loaf silhouettes.
- Clean Godot headless import and demo instantiation passed. Twelve distinct meshes loaded with a single surface each and color and UV arrays. Tests exercise resource loading. No in-editor visual or physics signoff.
- Dependency tests cover shared children, cycles and missing references. No production dependency graph yet.

## Known issues and lessons

Overlapping separate solid parts allow fast editing but retain hidden faces. UVs repeat a triangle template and need new unwraps for painting or baked lightmaps. The lantern needs an engine light for illumination. Automatic box collision would block the open shelter, so use separate posts. No LODs at these budgets.

Blender and Godot use different lighting. PNG checks cannot detect stale artwork or judge style. The local GLB reader covers this exporter only. Studio scale, orientation, pivot and vertex color retention require a manual Roblox Studio import. No Roblox, 2D, Graphify or 4.7.2 test claim. Hosted workflow results belong to the PR.
