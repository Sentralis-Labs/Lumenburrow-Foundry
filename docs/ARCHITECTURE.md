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

Dimensions, bounds and sockets use GLB XYZ meters in local space. Null texture, rig and animation mean absent. Collision suggestions describe possible consumer settings. No physics shapes ship. Dependencies are permanent IDs. Every pilot model is standalone. The packer visits dependencies first, rejects cycles or unresolved references and checks content hashes. Its manifest retains upstream source and preview pointers.

Search scans one JSON map and returns only ID, triangle count and title. Combine lowercase substring terms with --category or --tested godot-3d/4.8.stable.official.6b1d9928d. Targets express intent. Only tested lists verified builds. Regeneration drops evidence when the hash changes. Geometry status covers the local reader, independent of engine evidence.

Graphify can be evaluated against Python imports, Markdown links and explicit ID edges. Binary interpretation and integration remain unverified. Keep visual queries in the catalog. Measure load time and memory before adding SQLite or collection shards.

The tiny pilot regenerates in memory for comparison. Writes skip identical GLBs. The optional check --base revision skips unchanged per-file inspection for preview or portable-only diffs against a trusted baseline. Shared code or catalog changes trigger full checks. CI skips documentation-only PRs and always tests the assembled scene on qualifying runs. Local imports reuse the Godot cache. No CI artifacts or release uploads are created.
