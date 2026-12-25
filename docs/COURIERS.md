# Orchard Couriers · rig pilot 0.1.0

[Loaded walk contact sheet](../showcase/couriers-v0.1.0-contact-sheet.png) · [Source](../source/couriers.py) · [Godot fixture](../engines/couriers/pose.gd)

The letter clerk carries tied envelopes and the parcel runner holds a box. Both use the same 16-joint skeleton. The broad hat, satchel, uniform and envelope bundle distinguish the clerk from the runner’s peaked cap, braids, backpack and wrapped box.

## Using the pilot

The hosted Orchard Couriers workflow builds a review ZIP with the two animated GLBs, a per-model manifest, pack checksums and the license notice. Use the full package for review. These files are separate from the static catalog and do not count toward its total.

1. Open either GLB in Godot 4.8 stable. Both use +Y up and face +Z, with meters as the unit.
2. Use the idle clip for standing and the walk clip for carrying. Set playback to loop. Both clips contain one second of motion with a closing key.
3. Translate the actor along local +Z at 0.668 m/s during the walk. Scale displacement together with playback speed. The character walks in place in the file.
4. Keep the load on the parcel joint. The hands are posed for a fixed two-handed grip. The game supplies collision and navigation.

## Verification

The source stores joint centers in Z-up author coordinates. Each vertex has one rigid influence. Inverse bind matrices convert mesh coordinates to the local rest pose. The gait solver uses two equal leg segments and holds the boot level during stance. The hosted Godot fixture samples both clips at 32 positions each and checks ankles and hands against expected positions. Blender 5.3.0 renders eight phases of the walk from the same exports.

This is a rig and motion pilot. No soft deformation, retargeting, terrain adaptation or Roblox Studio compatibility is claimed. Original Foundry models and motions are CC0 1.0. The generator and validation code retain MIT.
