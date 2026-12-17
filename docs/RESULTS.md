# Pilot report · 2026-12-16

## GitHub-hosted production

[Run 49941250332](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/actions/runs/49941250332) passed on standard Ubuntu 24.04 at d545019. The runner generated the catalog and GLBs, rendered all twelve models and the market in Blender 5.3.0, imported twelve unique meshes in Godot 4.8 stable, verified 19 collision shapes and the surface and capsule checks, captured three views, validated 4,458 triangles and verified the twelve-asset package. The review artifact expires after three days. No Studio test ran in Actions.

## Earlier pilot observations

Windows, Python 3.12.10, Blender 5.3.0 (02f0899d78e3), Godot 4.8.stable.official.6b1d9928d.

- Twelve GLBs, 4,458 triangles across the unique models. Regeneration matched. Checked container structure, dimensions, pivots, face normals, finite attributes, UV triangle area, material settings, budgets, preview dimensions and PNG checksums.
- Blender imported the GLBs and produced twelve individual renders plus the assembled market. Visual review led to fixes for coplanar trim, a floating bench, jug handle continuity and loaf silhouettes.
- Clean Godot headless import and demo instantiation passed. Twelve distinct meshes loaded with a single surface each and color and UV arrays. The follow-up verified 19 static shapes including the floor, six ray heights and six capsule positions. These are stationary queries. Dynamic movement and full playtesting remain outside this test.
- Visual review of Godot runtime views prompted camera and lighting adjustments for clipped trees and dark shadows. The fence now fits its two-meter snap interval. The demo uses separate canopy posts, a roof proxy and trunk-only tree collision.
- Dependency tests cover shared children, cycles and missing references. No production dependency graph yet.

## Manual Studio evidence, separate from CI

On 2026-12-16 Roblox Studio 0.751.0.7511587 inserted **cinderfair.canopy only** into a blank place with cloud upload disabled. The preview and viewport showed the striped fabric, posts and colored trim. The import used Meter, Anchored and Set Pivot to Scene Origin. The original file SHA-256 was `6c194a7518c641283be95537deb171257f8cafce4bfa8973d0864ce1fe31de1d`.

The session ended before numeric scale, pivot offsets or Studio physics were measured. No other model has a confirmed Studio import. This observation does not qualify the whole collection for Roblox. Further desktop sessions require explicit approval under [the sampling policy](../CONTRIBUTING.md).

## Known issues and lessons

Overlapping separate solid parts allow fast editing but retain hidden faces. UVs repeat a triangle template and need new unwraps for painting or baked lightmaps. The lantern needs an engine light for illumination. Automatic box collision would block the open shelter, so use separate posts. No LODs at these budgets.

Blender and Godot use different lighting. PNG checks cannot detect stale artwork or judge style. The GLB reader covers this exporter only. No 2D, Graphify or 4.7.2 test claim. Hosted workflow results belong to the PR.
