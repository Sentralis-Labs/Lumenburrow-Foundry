# Foundry contributor instructions

Stay in this repository. Work on development branches and open pull requests. Leave main and releases to maintainers. Keep private implementation details, credentials and proprietary art out of contributions.

Read CONTRIBUTING.md and the relevant collection guide before editing. Preserve permanent IDs and source recipes. Record only engine versions actually tested against the current bytes.

## Execution policy

Use standard GitHub-hosted runners exclusively for all possible asset generation, rendering, Godot imports, testing, packaging and validation. Use the cloud exclusively. Any owner desktop access requires separate, explicit approval. Never use it as a worker, cache, fallback or scheduled dependency. Do not configure self-hosted or larger runners. Fix failures on the development branch and rerun Actions. Keep job tokens read-only and untrusted contributions isolated from secrets.

Roblox Studio on the owner's PC requires explicit approval for the specific session and scope before launch. Limit it to small representative batches, new categories or significant pipeline changes. Never iterate through the whole library. No background Studio automation. Keep uploads off. Report manual observations separately from automated preflight checks and never extrapolate to untested IDs.

Obtain owner approval before merging into main, publishing releases, destructive operations, changing licensing or incurring costs.
