# Continuous production roadmap

The GitHub issue is the source of truth for each outstanding assignment. Search open issues and PRs before starting. Claim one issue per change, identify shared file owners, and link the development branch, PR and successful Actions run. When validation finishes, record the evidence and pick the highest-priority unblocked issue. Leave authorization-dependent items in review. Rebase dependent work through review when its base changes. A Discord Done button never closes a GitHub issue.

| Priority | Lane | Assignment | Exit evidence |
| --- | --- | --- | --- |
| P1 | E · QA and optimization | [Committed inventory](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/23) | Independent inventory report and regression checks |
| P2 | D · Roblox | [Import profile](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/6) | File preflight, approved representative session and scoped evidence |

### Completed assignments

| Priority | Lane | Assignment | Exit evidence |
| --- | --- | --- | --- |
| P1 | A · Production infrastructure | [Collection staging and compressed previews](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/18) | All three collections on hosted runners and strict PR comparisons |
| P2 | D · Roblox | [Sample file automation](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/19) | Hosted checksums and blank Studio form |
| P1 | A · Production infrastructure | [Separate staging and PR validation](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/16) | Hosted generation and strict PR run |
| P1 | E · QA and optimization | [Pack provenance and sparse selections](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/15) | Negative cases and a mixed bundle from a sparse checkout |
| P0 | E · QA and optimization | [Review #1](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/2) | Hosted run, visual and provenance review, clean checks and merge decision |
| P1 | A · Production infrastructure | [Versioned Cinderfair candidates](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/3) | ZIP contents, checksums and three checked image names |
| P1 | B · Godot 3D | [Wayside Rest](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/4) | Three purposeful props, snap and clearance checks, staged scene |
| P1 | C · Godot 2D | [Wayfinding icons](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/5) | Transparent atlas, 32 px cell tests, Godot import and visible demo |
| P2 | E · QA and optimization | [Catalog scale trial](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/7) | Hosted benchmarks at 1k and 10k with a storage decision |
| P1 | B · Godot 3D | [Cinderfair traders](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/13) | Two models, loaded-cart clearance, physics and selective package |

Lane A owns workflows, catalog contracts and package format. B and C own separate collection directories and data. D owns engine adapters. E owns independent acceptance checks. Changes to shared contracts land in A before dependent collections use them. Avoid multiple PRs editing the same registry or workflow simultaneously.

## Delivery

Routine production uses standard GitHub-hosted runners only. Foundry Build independently reads GitHub every minute. Keep CI results and PRs visible to #ci-runner, merge and release milestones to #build-lanes, and open issues to #to-do. For #showcase, commit the compressed contact sheet under showcase/ on the reviewed development branch. For release candidates, stage collection-vX.Y.Z-contact-sheet.png, collection-vX.Y.Z-preview.png and collection-vX.Y.Z-showcase.png. Only attach reviewed files to an explicitly authorized release. Temporary Actions artifacts do not count as published assets.

No webhook, Worker change or Discord credential belongs here. Route any new notification requirement to the independent reviewer. A release, license change, destructive action, paid service or desktop access requires prior owner approval.

## Longer term

Add complementary modular buildings and terrain with snap tests. Track Git growth. Keep small masters in Git and plan checksum-addressed, selectively downloadable large bundles on approved storage before adding heavy textures or audio. Require explicit release approval.
