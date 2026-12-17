# Lumenburrow Foundry

Reusable game art from Sentralis Labs. **Cinderfair** is a twelve-piece medieval market kit with editable procedural sources and standalone glTF 2.0 files. The pilot targets Godot 4.8 stable in 3D. Roblox Studio evidence covers only the canopy. A dedicated Godot 2D collection is pending.

![Cinderfair market rendered in Blender](previews/market.png)

## Pick a prop

Open the [illustrated inventory](docs/CINDERFAIR.md) for direct GLBs. Drop one into a Godot project and instantiate its imported scene. Use a material that reads vertex colors in other viewers.

Search [the catalog](catalog/assets.json) or use `python foundry.py search medieval --category food --limit 3` in a checkout. For a custom bundle, maintainers can select IDs in the [hosted workflow](.github/workflows/check.yml) once available on the default branch. The package includes dependencies, a filtered manifest and the license notice.

## Hosted production

Standard GitHub-hosted runners generate GLBs, render Blender previews, import the demo in Godot, check collisions, capture three views and package the results. A qualifying PR starts the workflow. Review bundles expire after three days. No personal computer needs to remain online. Roblox Studio is a separate, explicitly approved sample test.

[Production guide](CONTRIBUTING.md) · [Asset contract](docs/ARCHITECTURE.md) · [Tests and known issues](docs/RESULTS.md) · [Roadmap](ROADMAP.md) · [MIT and CC0 terms](LICENSING.md)
