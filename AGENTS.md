# Foundry contributor instructions

For asset lookup, start with [the retrieval guide](docs/AI.md) or run `python3 discover.py --help`. Use permanent IDs and the catalog’s exact paths and test evidence.

Stay in this repository. Work on development branches and open pull requests. Never push directly to main. Keep private implementation details, credentials and proprietary art out of contributions.

Read CONTRIBUTING.md and the relevant collection guide before editing. Follow the descriptive naming convention in CONTRIBUTING.md. Register new titles in collection_names.json and list them alphabetically by title in COLLECTIONS.md and by subject and format in BROWSE.md. Add each collection to its art style folder under styles/ and update the style count. Keep the README concise and focused on using assets. Preserve permanent IDs and source recipes. Record only engine versions actually tested against the current bytes.

## Execution policy

Use standard GitHub-hosted runners exclusively for all possible asset generation, rendering, Godot imports, testing, packaging and validation. Use the cloud exclusively. Before any work using the owner’s computer, give the owner the exact scope and estimated time to completion, including setup and cleanup. Obtain explicit approval of both for that session before starting. Pause and obtain a revised estimate approval before exceeding the agreed window or expanding scope. Never use it as a worker, cache, fallback or scheduled dependency. Do not configure self-hosted or larger runners. Fix failures on the development branch and rerun Actions. Keep job tokens read-only and untrusted contributions isolated from secrets.

Local Roblox Studio use requires explicit approval for the specific session and scope before launch. Limit it to small representative batches, new categories or significant pipeline changes. Never iterate through the whole library. No background Studio automation. Keep uploads off. Report manual observations separately from automated preflight checks and never extrapolate to untested IDs.

Use tools/<pack>_preview.py for a collection-specific renderer and select that path in its own workflow. Reserve tools/render*.py for shared code because that pattern triggers all 3D pack checks. Check the hosted Renderer scope result before opening a PR that adds a matching filename. Register intentional new shared renderer names in .github/workflows/renderer-scope.yml after reviewing the affected workflows.

For Cinderfair, Wayside Rest and Wayfinding batches needing generated files, use stage/<batch> for hosted generation before submitting the reviewed outputs on a development PR. Only successful pull_request checks qualify for merge. Never count a push or manual generation run as PR validation.

The repository owner grants standing approval to merge clean, validated PRs through the existing merge lane. Do not ask again for routine merges. Merge reviewed, non-draft PRs only after checking the exact head, intended base, successful required checks and absence of unresolved issues. Keep changes needing owner decisions open. Obtain owner approval before publishing releases, destructive operations, changing the licensing policy or incurring costs.

Use owner-action only for specific decisions or actions pending from the repository owner. State the ask on the issue. Remove the label promptly after the decision, even if routine production continues. Keep routine work unlabeled. Commit one reviewed compressed contact-sheet or showcase PNG per collection under showcase/ on its development branch when ready for visual review. Use the existing notification service. Do not create duplicate delivery workflows.

## Standing asset authorization

All existing and future original Foundry game assets are preapproved under CC0 1.0 Universal (CC0-1.0). Apply it without individual approval. Keep code, scripts and production tools under MIT. Exclude Sentralis Labs branding, logos, mascots and proprietary Lumenburrow application assets. Record provenance, source, license and version for every asset and pack. Never relicense third-party material by assumption. Verify rights and retain original terms. Hold ambiguous material and escalate genuine licensing conflicts to the repository owner.

Review visuals and technical results autonomously. Check hosted renders, metadata, licensing and exact-head CI, then merge clean work through the existing PR lane. Routine review, original CC0 art and passing merges do not need owner-action. Keep desktop access, Studio sessions, paid services and release publication behind their existing approval gates.
