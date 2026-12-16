# Production and review

Use a development branch and a full checkout. Run from the repository root with Python 3.12, Blender 5.3.0 and the official Godot 4.8 stable executable (console executable on Windows).

1. Check provenance and redistribution rights. Document the design purpose, collection fit and any new dependencies. Keep one stable ID per useful object.
2. Edit source/market.py and register the recipe and demo placement. Update the inventory, budgets and engine fixture count when expanding the collection.
3. Run the following in order. Substitute executable paths as needed.

```sh
python foundry.py build
blender -b --factory-startup --python-exit-code 1 -P tools/render.py
python godot_test.py /path/to/godot --record
python foundry.py check
python -m unittest
```

Append `-- jug bread` to the Blender command to redraw only those models and the shared demo. Renders use CPU Cycles. For a cold import use a fresh checkout. Avoid committing build/, local tools or engine caches.

4. Inspect silhouettes, undersides, seams, color separation, scale, contacts and prop clearance. Compare individual PNGs with the market view. Check visual changes in the target editor before production approval.
5. Submit a PR with affected IDs, rights, previews, commands run and outstanding issues. Maintainership review covers visual quality, license and CI. Keep changes small. No automated publishing.
