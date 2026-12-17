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

Graphify can be evaluated against Python imports, Markdown links and explicit ID edges. Binary interpretation and integration remain unverified. Keep visual queries in the catalog. Measure load time and memory before adding SQLite or collection shards.

## Execution boundary

The Foundry workflow uses a fresh standard GitHub-hosted Ubuntu 24.04 runner. All inputs come from the repository, workflow inputs and checksum-pinned engine downloads. There is no desktop service, Studio process or self-hosted runner dependency. Pull requests run with read-only repository access and no persisted checkout credentials. Documentation-only changes skip production.

1. Generate the small pilot in memory, skipping identical GLB writes. Compare generated files against the PR base to select preview work. A renderer edit or manual rebuild renders every pilot preview. Layout edits also refresh the shared scene.
2. Render with Blender 5.3.0 CPU Cycles. Import the whole staged scene with Godot 4.8 stable, run headless physics probes and capture review views with Xvfb and software OpenGL.
3. Check the complete pilot, verify selected package hashes and dependency closure, then retain a review bundle for three days. The final drift check compares tracked GLBs and catalog files. Review images visually because different CPU builds can produce different PNG bytes.

Only Godot evidence is written by the hosted engine test. Separate manual Studio observations belong in RESULTS.md. No hosted step launches Studio, writes back to the repository or publishes a release.

## Selective bundles

On hosted runners, include catalog, source and tools in a cone-mode sparse checkout. Root files include the CLI and license notice. The source directory supplies the provenance checks. For example, run `python3 foundry.py pack wayside.direction-post wayfinding.inn cinderfair.crate`. Missing portable files are read from Git at HEAD. A sparse checkout limits working tree size. Actual network savings depend on partial clone support.

Verify the selected IDs in manifest.json and the exact file set in pack.json. Derived files must point back to known IDs. CI tests this path against a fresh sparse working tree with no portable directory.
