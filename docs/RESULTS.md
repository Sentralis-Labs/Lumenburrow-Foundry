# Engine support and test results

The [catalog audit](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/actions/runs/50391811797) covered 5,958 assets in 733 collections at [this revision](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/commit/7e5f1af0a0d8f377d263417d598c74ddbbdf8815). Check the catalog entry for the version and file hash of the asset you use.

| Target | Evidence | Limits |
| --- | --- | --- |
| Godot 4.8 stable · 3D | 3,330 GLBs passed import, instantiation, material, transform, bounds and shape checks. | Gameplay tests cover selected assemblies, including the Modular Timber Buildings doorway and Griffin Courier Roost stairs. |
| Godot 4.8 stable · 2D | 2,628 PNGs matched their atlas regions. Recipe checks covered 256 frames in 64 strips. | Frame order and playback settings were checked against the source artwork. |
| Roblox Studio | One historical canopy import is documented below. | File checks and Godot results cannot establish Studio compatibility. |

## Practical limits

Standalone GLBs contain geometry. Use the catalog’s collision boxes to reproduce the intended openings and clearance. For example, a single box around the market canopy would block the shelter. Vertex colors require a compatible material. The pilot’s UVs need a new unwrap for texture painting or baked lightmaps.

[Asset format](ARCHITECTURE.md) · [Studio sample](STUDIO_SAMPLE.md) · [Detailed quality checks](../quality/README.md)

## Medieval Market Props pilot

<a name="cinderfair-pilot"></a>

[Run 49941250332](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/actions/runs/49941250332) passed on standard Ubuntu 24.04 at d545019. The runner generated the catalog and GLBs, rendered all twelve models and the market in Blender 5.3.0, imported twelve unique meshes in Godot 4.8 stable, verified 19 collision shapes and the surface and capsule checks, captured three views, validated 4,458 triangles and verified the twelve-asset package.

### Manual Studio observation

On 2026-12-16 Roblox Studio 0.751.0.7511587 inserted **cinderfair.canopy only** into a blank place with cloud upload disabled. The preview and viewport showed the striped fabric, posts and colored trim. The import used Meter, Anchored and Set Pivot to Scene Origin. The original file SHA-256 was `6c194a7518c641283be95537deb171257f8cafce4bfa8973d0864ce1fe31de1d`.

The current canopy has revised support beams and has no Studio result. The session ended before numeric scale, pivot offsets or Studio physics were measured. No other model has a confirmed Studio import. This observation does not qualify the whole collection for Roblox.
