# Asset contract v1

The permanent key is collection.slug in lowercase ASCII kebab case. Never recycle one. File stems match slugs within this pilot. Version changes describe the asset independently of the engine. The [static model schema](../catalog/schema.json) describes [assets.json](../catalog/assets.json). The generator enforces the pilot contract through exact record regeneration. A separate reader checks the exported subset.

| Location | Responsibility |
| --- | --- |
| source/market.py | Editable recipes and demo placements in meters, Z up, front toward negative Y |
| source/mesh.py | Convex face triangulation and single-mesh GLB export mapping (x,y,z) to (x,z,-y) |
| portable/ | Self-contained Y-up models facing +Z, identity transforms, bottom origin |
| previews/ and tools/render.py | Blender reference images from exported files |
| catalog/ | ID map, schema and SHA-256 keyed engine evidence |
| engines/godot/ and godot_test.py | Isolated import and demo assembly under build/ |
| foundry.py and tools/validate.py | Discovery, packaging, reproducibility and geometry checks |

Dimensions, bounds and sockets use GLB XYZ meters in local space. Null texture, rig and animation mean absent. The catalog carries static box centers and full sizes in collision_boxes_m from source/collision.py. The Godot adapter builds physics bodies from these records. Standalone GLBs contain geometry only. Small display items have no blocking shapes. Dependencies are permanent IDs. Every pilot model is standalone. The packer visits dependencies first, rejects cycles or unresolved references and checks content hashes. Its manifest retains upstream source and preview pointers.

Search scans one JSON map and returns only ID, triangle count and title. Combine lowercase substring terms with --category or --tested godot-3d/4.8.stable.official.6b1d9928d. Targets express intent. Only tested lists verified builds. Regeneration drops evidence when the hash changes. Geometry status covers the local reader, independent of engine evidence.

## Engine evidence

Use the [test report](RESULTS.md) to check which behaviors were verified. The catalog records the tested build for each asset. A changed file needs fresh evidence.

## Selective bundles

On hosted runners, include catalog, source and tools in a cone-mode sparse checkout. Root files include the CLI and license notice. The source directory supplies the provenance checks. For example, run `python3 foundry.py pack wayside.direction-post wayfinding.inn cinderfair.crate`. Missing portable files are read from Git at HEAD. A sparse checkout limits working tree size. Actual network savings depend on partial clone support.

Verify the selected IDs in manifest.json and the exact file set in pack.json. Derived files must point back to known IDs. CI tests this path against a fresh sparse working tree with no portable directory.
