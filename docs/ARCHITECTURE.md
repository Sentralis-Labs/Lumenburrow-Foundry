# Asset format and downloads

Find a collection in the [index](../COLLECTIONS.md) and open its guide for scale, placement and import settings. Each asset has a permanent ID such as `cinderfair.crate`. Asset and collection versions can differ.

| Folder | Contents |
| --- | --- |
| [portable](../portable/) | Individual GLBs, PNGs and texture atlases |
| [catalog](../catalog/) | IDs, dimensions, file hashes, licenses and engine records |
| [source](../source/) | Editable recipes |
| [previews](../previews/) | Individual renders and example scenes |
| [showcase](../showcase/) | Collection contact sheets |

## 3D models

GLBs use meters, with +Y up and +Z forward. Bounds, sockets and collision boxes use local coordinates. Each box has a center and full dimensions. Add boxes separately when importing a scene. Small decorative items can have no collision.

The [Medieval Market Props catalog](../catalog/assets.json) and [model schema](../catalog/schema.json) illustrate the format. Materials use vertex colors. A null texture, rig or animation means the feature is absent.

## 2D art

Use the catalog’s pixel region to extract a sprite from its atlas. The anchor sets its placement within the frame. Use nearest filtering and lossless import for pixel art. See [Navigation Icons frame metadata](../catalog/wayfinding.json).

## Search and packaging

From a repository checkout, search the combined catalog by collection title, permanent key, asset name, tag or category. The [name directory](../collection_names.json) maps the part of an ID before the dot to its display title. Historical previews and recipe descriptions may show the original key. To make a bundle, supply asset IDs and a new output directory.

```sh
python3 foundry.py search "Fantasy Spell Icons"
python3 foundry.py search medieval --category food --limit 3
python3 foundry.py pack wayside.direction-post wayfinding.inn cinderfair.crate --out build/selection
```

The packer includes dependencies and checks file hashes. See `manifest.json` for asset records, `pack.json` for file membership and `LICENSING.md` for reuse terms.

## Engine records

The `targets` field describes intended support. The `tested` field records builds checked against specific file hashes. See [test results](RESULTS.md) for coverage and limitations.
