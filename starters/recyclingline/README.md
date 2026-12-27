# Recycling Line · 0.1.0

Start the conveyor with Space. Sort the leftmost device according to its condition. Press A for working devices, S for faulty ones or D for broken ones. Incorrect routing adds a device immediately. Another arrives every four seconds while devices remain. Clear all 15 before the sixth spot fills. Space pauses or resumes the belt. Press R to restart.

Extract `recyclingline-v0.1.0.zip`, import project.godot in Godot 4.8 stable, then press F5. Edit main.gd for game rules and stage.gd for shared drawing helpers.

From a repository checkout, `python3 tools/craft_starters.py recyclingline` assembles the project and archive under build/. Run the assembled project with `-- --verify` to exercise the playthrough and write review.png.

MIT code and original CC0-1.0 art from Sentralis Labs. See the packaged manifest.json for stable asset IDs, source recipes, versions and hashes.

[Showcase](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/blob/main/showcase/recyclingline-v0.1.0-showcase.png)
