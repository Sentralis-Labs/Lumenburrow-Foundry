# Production and review

Use a development branch and a pull request. All routine work runs on standard GitHub-hosted Ubuntu runners. The owner's PC can be offline throughout. No worker, local tool installation, network share or personal credentials are required.

1. Check provenance and redistribution rights. Document the design purpose, collection fit and any new dependencies. Keep one stable ID per useful object.
2. Edit source/market.py and source/collision.py. Register the recipe, proxy policy and demo placement. Update inventory, budgets and the engine fixture counts as needed.
3. For a collection batch needing generated outputs, push the recipe to a dedicated `stage/<batch>` branch first. The hosted generation run checks geometry, renders, engine imports, physics and packaging. Inspect its job summary for changed files. Generation alone cannot qualify a merge. Create a `dev/<batch>` branch from the reviewed staging commit and include the reviewed outputs before opening the production PR. A stage push builds Cinderfair, Wayside Rest and Wayfinding. Review the Foundry and Wayfinding artifacts. Both include compressed contact sheets under showcase/ and a review-images.json inventory. On production PRs the Wayside and Wayfinding checks compare whole generated model or icon directories when those jobs run. For ordinary changes use the development branch directly. The Foundry workflow runs on code and asset changes. For a full rebuild once the workflow is on the default branch, use Actions → Foundry → Run workflow and select the development branch. Leave assets blank for Cinderfair or enter space-separated IDs such as `cinderfair.jug cinderfair.fence`. Selection limits the distribution package. The pilot demo still tests the full kit.
4. Inspect the run log and download its three-day review artifact. Compare Blender previews and the front, rear and detail Godot views for silhouette, seams, color, contact and clearance. Check the package manifest and the physics results. Treat untrusted artifacts as data. Never execute contributed code on the owner's machine.
5. If generated outputs have changed, review and commit the corresponding package/portable files, catalog files and previews from the hosted run to the development branch. Preserve repository paths. Every production PR still fails on stale models, stale catalog records or missing tracked outputs. A staging success never replaces that check. Push the corrected files and wait for fresh checks. Fix failures through Actions rather than local retries.
6. Summarize IDs, rights, visual review, hosted run link and remaining limitations on the PR. No job merges or publishes. Ask before any paid resource use.

## Roblox Studio exception

Automated geometry checks, metadata checks and Godot tests provide no Studio compatibility result. Keep Studio outside CI. Request explicit owner approval **before each session** with a reason and a short list of IDs. Allowed reasons are a representative batch, a new category or a significant pipeline change. Skip this step for routine throughput. Never test thousands of assets individually.

After approval use only the agreed sample from the hosted package in an isolated place. Disable Upload to Roblox, choose Meter, enable Anchored for static scenery and set the pivot to scene origin. Check dimensions, orientation, color, pivot and clearance. Record the Studio build, date, tested file hashes, observed results and untested behavior separately. Do not promote a sample to a collection-wide claim.

## Committed inventory

The Committed inventory job uses its own clean checkout for relevant PRs, updates to main and manual runs. Use the post-merge artifact for links pinned to the permanent main commit. It reads the files before any regeneration. Its three-day inventory.json includes commit-specific links, SHA-256 hashes, file sizes, provenance and previously recorded tests. Open the summary to find the collection sheets. Run-specific engine results come from the production jobs. Studio evidence stays separate.

When adding a collection or bumping a pack version, update COLLECTIONS in tools/inventory.py alongside the pack metadata and reviewed sheet. Register derived portable outputs such as the icon atlas separately from standalone asset IDs. Missing or unclaimed portable files fail review.

For new 3D packs, register the folder in MODEL_FOLDERS alongside COLLECTIONS and add a source and production note to PROVENANCE.md. Keep individual catalog and pack provenance complete. A new model collection alone requires no changes to the pack command or shared license notice.

For 2D packs register the folder in PIXEL_FOLDERS and COLLECTIONS, check the atlas in the inventory audit and add a source note to PROVENANCE.md. Put new collection-specific Godot checks under engines/pixel/<collection>/ and import with the shared engines/godot2d/project.godot. Trigger the pack workflow on both paths. Preserve validation of all existing packs on shared changes.
