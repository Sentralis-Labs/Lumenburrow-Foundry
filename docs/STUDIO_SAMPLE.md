# Three-model file preflight

The [hosted workflow](../.github/workflows/studio-sample.yml) runs on relevant PRs or manual dispatch. It uses the catalog and original recipes to verify only the three selected files. Download the three-day artifact to review the ZIP inventory, checksums and blank observations.json. The ZIP contains the original GLBs, manifests and licensing notice. The form stays outside the asset pack.

## Scope of evidence

The file checks confirm bytes, geometry, ground pivots, dimensions in meters and the number of catalog proxy boxes. Fence sockets must be one meter to either side of the origin. The GLBs do not install collision boxes in Studio. A green result provides no Studio measurements. Keep the earlier canopy observation in [the pilot report](RESULTS.md) separate.

## Manual session

[Issue #6](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/6) tracks separate owner approval. Only after explicit session approval, use the [sampling procedure](../CONTRIBUTING.md#roblox-studio-exception) in an isolated place with uploads off. Use only the canopy, fence and jug. Record source hashes, settings, build, UTC date, observed dimensions in studs, pivot, orientation, vertex colors and collisions. Preserve untested fields. Never apply a result to other models or revisions.
