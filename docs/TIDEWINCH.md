# Cliff Supply Cable and Landing · 0.1.0

[Contact sheet](../showcase/tidewinch-v0.1.0-contact-sheet.png) · [Assembled cable](../previews/tidewinch/tidewinch-v0.1.0-preview.png) · [Catalog](../catalog/tidewinch.json) · [Recipe](../source/tidewinch.py)

## Foundry Classic · Caves and mining

Set the high sandstone seat and the lower stop wharf 4 m apart on X. The fixed shuttle runs downhill toward positive X. To assemble the suspended load, place each piece at the following local coordinates in Godot with zero yaw.

| Component | X | Y | Z |
| --- | --- | --- | --- |
| Sandstone seat | −2 | 0 | 0 |
| Upper terminal | −2 | 1.2 | 0 |
| Stop wharf | 2 | 0 | 0 |
| Lower terminal | 2 | 0.4 | 0 |
| Twin lines and shuttle | 0 | 2.606 | 0 |
| Supply sling | 0 | 1.3 | 0 |

Place the hand capstan, drag sled and signal across a separate clear lane as in the demo. Both terminals reuse one model. These are static game props. Implement any motion, rope behavior, controls or loading separately.

Import the CC0-1.0 GLBs in meters with +Y up and vertex colors. Use catalog centers and full sizes for the static proxies. Only the shuttle portion of the twin line model has collision. Hosted Blender 5.3.0 renders the assembled display. Godot 4.8 stable verifies imports, proxy centers and a capsule route. Additional checks cover component connectivity and five mounting contacts. Roblox Studio remains untested.
