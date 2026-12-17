# Production and review

Use a development branch and a pull request. All routine work runs on standard GitHub-hosted Ubuntu runners. The owner's PC can be offline throughout. No worker, local tool installation, network share or personal credentials are required.

1. Check provenance and redistribution rights. Document the design purpose, collection fit and any new dependencies. Keep one stable ID per useful object.
2. Edit source/market.py and source/collision.py. Register the recipe, proxy policy and demo placement. Update inventory, budgets and the engine fixture counts as needed.
3. Push the branch and open or update a PR. The Foundry workflow runs on code and asset changes. For a full rebuild once the workflow is on the default branch, use Actions → Foundry → Run workflow and select the development branch. Leave assets blank for Cinderfair or enter space-separated IDs such as `cinderfair.jug cinderfair.fence`. Selection limits the distribution package. The pilot demo still tests the full kit.
4. Inspect the run log and download its three-day review artifact. Compare Blender previews and the front, rear and detail Godot views for silhouette, seams, color, contact and clearance. Check the package manifest and the physics results. Treat untrusted artifacts as data. Never execute contributed code on the owner's machine.
5. If generated outputs have changed, review and commit the corresponding package/portable files, catalog files and previews from the hosted run to the development branch. Preserve repository paths. The final PR check can fail for outdated tracked models or catalog after the artifact is available. Push the corrected files and wait for fresh checks. Fix failures through Actions rather than local retries.
6. Summarize IDs, rights, visual review, hosted run link and remaining limitations on the PR. No job merges or publishes. Ask before any paid resource use.

## Roblox Studio exception

Automated geometry checks, metadata checks and Godot tests provide no Studio compatibility result. Keep Studio outside CI. Request explicit owner approval **before each session** with a reason and a short list of IDs. Allowed reasons are a representative batch, a new category or a significant pipeline change. Skip this step for routine throughput. Never test thousands of assets individually.

After approval use only the agreed sample from the hosted package in an isolated place. Disable Upload to Roblox, choose Meter, enable Anchored for static scenery and set the pivot to scene origin. Check dimensions, orientation, color, pivot and clearance. Record the Studio build, date, tested file hashes, observed results and untested behavior separately. Do not promote a sample to a collection-wide claim.
