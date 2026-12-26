# Cozy Village Starter Kit

Development specification · 0.1.0 · Cozy · postal errands and neighborhood roleplay

Collect a letter at the red pillar, deliver it to the sorting shelves and exchange a stamp at a shop. Keep the kiosk intact. The post room is a separate accessible building. Build two residences, sorting room, bakery, general store and garden workshop from shared bays. Count each bay once. Exclude assembled rooms, repeated placements and interaction proxies from the inventory.

## Existing CC0 source selection

Use the original catalog IDs, hashes, dimensions, collision boxes, version and recipe references. The Cozy directory controls style membership. Retain cream paper, mint enamel, cocoa beams and raspberry postal accents.

| Source | Local keys |
| --- | --- |
| lockhouse | floor wall entry lookout gable roof |
| pearbell | bell drop kiosk letters marker trolley |
| postroom | bench board cubbies frame scale |
| watchroom | bunk charts desk stand stove |
| capnook | bench seat table bed |
| jamleaf | cooling cupboard kettle roller sample sink |
| briarwalk | arch bank espalier obelisk planter standard |
| blushrow | ladder potting sling tree |
| petalshop | awning barrow board buckets counter spool |
| graftshop | bench rack carrier trench |
| cupule | lamp trough |

## New pieces

The 15 original IDs in the village namespace come from source/village.py. Door, gate, fence, path, grass, parcel, basket, crate, barrel, storage, loaf, oven and plaque fill gaps in the original sets. A twin pot chimney and striped shade distinguish the bakery and shop. The 69 inventory entries count each mesh once. All artwork is CC0-1.0. Keep LICENSE with MIT scripts and recipes.

## Installation candidate

Use the three-day cozy-village-review artifact from the development PR. The installer has not been exercised in Studio. Only use an approved isolated Studio session, with uploads disabled. The full assembly instructions describe the intended workflow for developers. A representative review must stay within its separately approved IDs.

1. Use an empty place with the origin free. Read the Luau sources. Insert Village.rbxmx as a local model under ServerStorage. The top instance should be a ModuleScript called Village.
2. Import Library.glb as one Model named Library in Workspace. Turn **Upload to Roblox** off. Select Meter, anchored, scene origin and keep individual meshes with their names and vertex colours. Do not merge meshes. Expect 69 named MeshParts, including pearbell_drop. A name mismatch stops installation before the demo is added.
3. In edit mode, run this once in the Command Bar.

```luau
require(game.ServerStorage.Village)(workspace.Library)
```

4. Find Cozy Village Starter Kit under Workspace and ServerStorage. The installer moves the input library to ServerStorage. The Workspace model contains Demo Environment, Configuration and Scripts. Start on the central lane near (0, 3, 0) studs. Play to enable the server controller. The kit adds no spawn or client scripts.
5. For an individual static model, import its GLB from individual or duplicate an archived template. A single GLB omits Roblox-specific parts, signs and scripts. A bare storage shell receives its lid during installation.

### Representative review

Keep Studio closed until session approval. A small import review can use lockhouse.entry, village.door, pearbell.drop and capnook.seat individually. Record the date, build, SHA-256, scale, facing, pivot, colour and clearance for each observed file. This cannot verify the full installer, prompts, physics, replication or device performance. Do not publish local mesh references.

## Customization

- Duplicate templates into Demo Environment before starting Play. Buildings includes six furnished assemblies with centre pivots. Individual pieces keep their FoundryId, collision geometry and ground pivot. Use the Move tool on the Model. The artwork is noncolliding. Transparent boxes provide static blocking. Adjust these boxes when changing silhouettes.
- Set Configuration.Interactions or an individual model's Interactive attribute to false to disable prompts and seats. Open passages first or move their leaves aside for a static scene. Edit the PointLight under Artwork → Bulb to change colour, range or brightness. Edit plaque text under Artwork → SurfaceGui → TextLabel.
- The server validates enabled state, character health, proximity, line of sight and cooldown. Doors and gates turn around their left edges. Chest lids lift about the back edge. Anchored parts move during a short tween with no free physics joints or idle animation loop. Leave swing areas clear. Closing does not detect obstructions.
- The red pillar grants one pending letter. Deliver to the Orchard cubbies for one stamp, up to 99. A florist counter, cupboard or oven trades a stamp for roses, jam or bread. Errands.luau stores demo attributes on the Player for this session only. No persistent inventory, currency service or remote dependency is included.
- Dimensions in layout.json are metres. Rows give ID, X, Y, Z, yaw in degrees, label and building name. Positive Z faces the street before rotation. The conversion uses 0.28 m per stud. Floor bays measure 2.5 m, paths 2 m and threshold tiles 1.3 m deep. Room floors and leaves start 0.125 m above ground at the walking surface. Use a 0.5 m planning grid and align the finer fixtures to their mounting coordinates.

## Rebuild and evidence

The Cozy village review job runs on a standard hosted runner. The build reads catalog sources, verifies hashes, exports additions, combines named GLB nodes and writes the installer and manifest. The preview stage uses Mesa with the emitted vertex colours. Open inventory.png, village.png, rear.png, interiors.png and previews for review. The cutaway hides roof modules. Native text, seats, lights and lids are added later and do not appear in these geometry views.

For another kit reuse the import and XML writers, define distinct recipes and layout rows, update the group policy, action bindings, style membership and counts, and replace the route probes. The build requires the repository source tree. The review folder stages only permanent additions for library review. Reused records retain their original catalog paths. Use individual and package_preview in manifest.json for artifact paths.

The reviewed layout has 328 placements, 26,458 unique triangles and 94,160 triangles across placements. Library.glb is 3,553,008 bytes. These are geometry measurements, excluding native additions. The hosted approach check samples 984 positions using a 0.8 m wide corridor and open leaves. It does not simulate a Roblox avatar or guarantee free movement away from the tested lines. The compiled Luau check covers the packaged sources. The isolated Errands test uses a mock Player and exercises duplicate mail collection, stamp limits, delivery without mail, invalid shops and three purchases. Collision, seat, lighting and movement behavior still need runtime observation. Check SHA256SUMS against the reviewed candidate before comparing versions.

No measured frame rate, peak client memory, mobile result, Studio version or streaming compatibility is claimed.

## History

0.1.0 development candidate adds six furnished rooms, the outdoor kiosk, markets, orchard walks, server errands, native interaction helpers, a mesh library and an XML installer. No release or Studio verification.

