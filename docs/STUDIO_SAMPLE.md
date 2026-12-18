# Three-model file preflight

The [hosted workflow](../.github/workflows/studio-sample.yml) runs on relevant PRs or manual dispatch. It uses the catalog and original recipes to verify only the three selected files. Download the three-day artifact to review the ZIP inventory, checksums and blank observations.json. The ZIP contains the original GLBs, manifests and licensing notice. The form stays outside the asset pack.

## Scope of evidence

The file checks confirm bytes, geometry, ground pivots, dimensions in meters and the number of catalog proxy boxes. Fence sockets must be one meter to either side of the origin. The GLBs do not install collision boxes in Studio. A green result provides no Studio measurements. Keep the earlier canopy observation in [the pilot report](RESULTS.md) separate.

## Recording Studio results

For the canopy, fence and jug, record the Studio build, date, import settings and file hashes with each observation. Use meters for import, anchor static scenery and set the pivot to the scene origin. Record dimensions in studs, orientation, vertex colors, pivot placement, collision and clearance. Mark untested behavior explicitly. Results apply only to the files and versions tested.
