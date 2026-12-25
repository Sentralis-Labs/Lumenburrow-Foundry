# Roblox Studio sample

The [file preflight](../.github/workflows/studio-sample.yml) covers the canopy, fence and jug from Medieval Market Props. It checks file hashes, geometry, ground pivots, dimensions in meters and catalog collision counts. The fence connectors sit one meter to either side of the origin.

The GLBs do not install collision boxes in Studio. See the [canopy observation](RESULTS.md#manual-studio-observation) for the scope of the manual import.

## Recording Studio results

For the canopy, fence and jug, record the Studio build, date, import settings and file hashes with each observation. Use meters for import, anchor static scenery and set the pivot to the scene origin. Record dimensions in studs, orientation, vertex colors, pivot placement, collision and clearance. Mark untested behavior explicitly. Results apply only to the files and versions tested.

## Full library file preflight

[Roblox static file preflight](../.github/workflows/roblox-files.yml) inventories every portable GLB. It checks hashes, meter dimensions, ground pivots, triangle normals, UVs, vertex colors and catalog proxy dimensions. The static profile requires a single embedded triangle mesh and applies the [20,000 triangle ceiling](https://create.roblox.com/docs/art/modeling/specifications) alongside stricter Foundry category budgets. Review the per-file results in roblox-files.json. Rigs need a separate profile.

This check operates on files only. It cannot establish Roblox import fidelity, Studio colors, engine collision behavior or moderation results. No Roblox account or uploads are involved.
