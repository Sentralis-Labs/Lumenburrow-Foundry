# Milestone 1 · 500 unique assets

[Live tracker and inventory progress](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/25). Start at 21 accepted assets. Aim for 300 distinctive 3D models and 200 2D sprites, tiles and icons. Adjust the mix as game scenes need it. A model shared across engines counts once. Do not count palette swaps, transformations, animation frames, packaging, demos or format conversions. Judge functional and visual differences as well as file hashes.

| Priority · lane | Collection issue | Art direction and scope |
| --- | --- | --- |
| P1 · B | [Oakrest cottage interior](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/26) | Bed with pillow and coverlet, high-backed chair, trestle dining table, iron-bound chest, three-shelf bookcase and hearth |
| P1 · C | [Hearthmarks trade icons](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/27) | Eight original 32 px signs for village trades |
| P1 · B | [Timbercross modular buildings](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/28) | Build timber infill wall, doorway, mullioned window, floor, roof slope and gable |
| P1 · B | [Greenhollow woodland](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/29) | Broadleaf oak, silver birch, stump, fallen log, fern and mushroom cluster |
| P2 · C | [Oldroad path tiles](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/30) | Top-down dirt road straights, bend, junctions, terminus and stepping stones |
| P2 · B | [Millbank smallholding](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/31) | Hay rack, wheeled plough, feed bin, chicken coop, well and millstone |
| P2 · B | [Vaultdeep underground kit](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/32) | Stone arch, broken column, cave mouth, rock shelf, stalagmite and drain |
| P2 · B | [Crosswalk urban streets](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/33) | Start a separate contemporary palette with transit shelter, hydrant, streetlight, bollard, bin and utility cabinet. |
| P2 · C | [Meadow life sprites](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/34) | Draw original animated insect and bird sprites |

Follow the open issues for current status. When a batch lands, update the tracker from the merged inventory and promote the next unblocked assignment. Maintain at least six open art assignments. At each completion add the next distinct collection brief from the reserve below, checking for overlap first. Use the GitHub connector for issue writes. Keep job tokens read-only.

Reserve in order: artisan workshop equipment, orchard and vineyard, canal locks and footbridges, alpine trail tiles, town facades, quarry props, garden herbs, library furnishings, temple mosaics, fishing wharf, urban park equipment and mushroom cave flora. Refill the reserve before it runs out. Keep Studio sample approval independent of all production lanes.

## Production process

The GitHub issue is the source of truth for each outstanding assignment. Search open issues and PRs before starting. Claim one issue per change, identify shared file owners, and link the development branch, PR and successful Actions run. When validation finishes, record the evidence and pick the highest-priority unblocked issue. Leave authorization-dependent items in review. Rebase dependent work through review when its base changes. A Discord Done button never closes a GitHub issue.

| Priority | Lane | Assignment | Exit evidence |
| --- | --- | --- | --- |
| P2 | D · Roblox | [Import profile](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/6) | File preflight, approved representative session and scoped evidence |

### Completed assignments

| Priority | Lane | Assignment | Exit evidence |
| --- | --- | --- | --- |
| P1 | E · QA and optimization | [Committed inventory](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues/23) | Independent inventory report and regression checks |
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

## Milestone verification and continued production

Use the [committed inventory run](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/actions/workflows/inventory.yml) to verify the 500-design baseline after Fernwick lands. The job compares GLB triangles across the library without vertex colors, translation, triangle order or quarter turns around the vertical axis. It checks cropped PNG patterns independently of palette values and quarter turns. Similar silhouettes, rescaling, arbitrary rotations and remeshed variants still require visual and functional review.

After the baseline, keep working through the [open briefs](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues?q=is%3Aissue+is%3Aopen) in priority order. Interleave the Stonecourt tiles (#131) and rooftop utilities (#144) with the burial hall (#146), alpine interiors (#148) and quarry (#149). Keep representative Studio evidence separate in #6.

## Longer term

Add complementary modular buildings and terrain with snap tests. Track Git growth. Keep small masters in Git and plan checksum-addressed, selectively downloadable large bundles on approved storage before adding heavy textures or audio. Require explicit release approval.
