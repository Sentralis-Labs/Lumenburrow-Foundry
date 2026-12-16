# Lumenburrow Foundry

Reusable game art from Sentralis Labs. **Cinderfair** is a twelve-piece medieval market kit with editable procedural sources and standalone glTF 2.0 files. The pilot targets Godot 4.8 stable in 3D. Roblox Studio verification and a dedicated Godot 2D collection are pending.

![Cinderfair market rendered in Blender](previews/market.png)

## Pick a prop

Open the [illustrated inventory](docs/CINDERFAIR.md) for direct GLBs. Drop one into a Godot project and instantiate its imported scene. Use a material that reads vertex colors in other viewers.

For selective downloads with Git and Python 3.12, run these commands from a fresh directory. Use the branch containing this pilot until merged.

```sh
git clone --filter=blob:none --sparse -b dev/market-pilot https://github.com/Sentralis-Labs/Lumenburrow-Foundry.git
cd Lumenburrow-Foundry
git sparse-checkout set catalog source
python foundry.py search medieval --category food --limit 3
python foundry.py pack cinderfair.apples cinderfair.counter --out build/shop
```

The new directory contains the selected GLBs, their dependency closure, license notice and filtered manifest. Git retrieves missing blobs at the checked-out commit. Use a full checkout for development.

## Try the demo

From a full checkout run `python godot_test.py /path/to/godot` with the official Godot 4.8 stable executable. Open `build/godot/project.godot` and run the main scene. It is a static composition with a camera, sun and floor.

[Production guide](CONTRIBUTING.md) · [Asset contract](docs/ARCHITECTURE.md) · [Tests and known issues](docs/RESULTS.md) · [Roadmap](ROADMAP.md) · [MIT and CC0 terms](LICENSING.md)
