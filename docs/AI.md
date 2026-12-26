# Find a game asset

## Retrieve one file without cloning

1. Resolve [main](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/commits/main/) to a full commit SHA. Use the same SHA for every request. The raw file base is `https://raw.githubusercontent.com/Sentralis-Labs/Lumenburrow-Foundry/<SHA>/`.
2. Read [collection_names.json](../collection_names.json) for collection keys and titles. Use [styles](../styles/) or [subjects](../BROWSE.md) to narrow a search. With a permanent ID, take the key before the first dot.
3. Fetch `catalog/<key>.json` under that base. For `cinderfair`, use [catalog/assets.json](../catalog/assets.json). Look up the complete ID in the JSON object.
4. Read `license`, `provenance`, `version`, `source` and `dependencies`. Fetch each dependency by ID. Append the exact `file` path to the raw base and verify the downloaded bytes against `sha256`. Stop on a mismatch. Use `preview` for visual selection.
5. Report the ID, commit, file URL, license and relevant `tested` entries. A `targets` entry describes intent. Keep automated Roblox file checks separate from actual Studio observations. See [engine coverage](RESULTS.md) and [licensing exclusions](../LICENSING.md).

| Requested asset | Permanent ID | Catalog | File |
| --- | --- | --- | --- |
| Medieval shipping crate | `cinderfair.crate` | [Market](../catalog/assets.json) | [GLB](../portable/crate.glb) |
| Inn map marker | `wayfinding.inn` | [Navigation](../catalog/wayfinding.json) | [PNG](../portable/wayfinding/inn.png) |

For models, check `dimensions_m`, `pivot` and collision data before placement. For pixel art, check `dimensions_px`, anchor and any atlas region or animation metadata. Preserve pixel edges with nearest filtering.

## Search across collections

Use Python 3.10+ with [discover.py](../discover.py), the collection directory JSON, `styles/` and `catalog/` at the same revision. Search reads only metadata and requires no engine, binary assets, network or installed packages.

```sh
python3 discover.py "medieval crate" --style classic --format glb --limit 3
python3 discover.py "inn" --collection wayfinding --target godot-2d --format png
python3 discover.py cinderfair.crate --limit 1
```

All query words must match as case-insensitive substrings across names, IDs, collection titles, subjects, styles, descriptions, categories, tags or themes. Exact IDs and names rank first. For strict ID lookup, check the returned ID for equality.

JSON schema version 1 returns `total`, `offset` and `results`. Each result includes `id`, `collection`, `title`, `subject`, `art_style`, `catalog` and the original record under `asset`. The curated style folder can be more specific than `asset.style`. Use `--limit` (1–100, default 10) and `--offset` for paging. An empty result list is valid.

To package a selection with its dependencies from a full checkout, run `python3 foundry.py pack cinderfair.crate wayfinding.inn --out build/selection`.
