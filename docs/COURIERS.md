# Orchard Couriers · 0.1.0

<a name="orchard-couriers--rig-pilot-010"></a>

[Loaded walk contact sheet](../showcase/couriers-v0.1.0-contact-sheet.png) · [Source](../source/couriers.py) · [Godot fixture](../engines/couriers/pose.gd)

## Foundry Cozy · Mail delivery

[Model files](../portable/couriers) · [Catalog](../catalog/couriers.json)

The letter clerk carries tied envelopes and the parcel runner holds a box. Both use the same 16-joint skeleton. The broad hat, satchel, uniform and envelope bundle distinguish the clerk from the runner’s peaked cap, braids, backpack and wrapped box.

<a name="using-the-pilot"></a>

## Godot setup

Use the two portable GLBs directly or download the versioned ZIP in the hosted Orchard Couriers artifact. Each character counts once across both clips. The ZIP contains the model manifest, pack checksums and license notice.

1. Open either GLB in Godot 4.8 stable. Both use +Y up and face +Z, with meters as the unit.
2. Use the idle clip for standing and the walk clip for carrying. Set playback to loop. Both clips contain one second of motion with a closing key.
3. Translate the actor along local +Z at 0.668 m/s during the walk. Scale displacement together with playback speed. The character walks in place in the file.
4. Keep the load on the parcel joint. The hands are posed for a fixed two-handed grip. The game supplies collision and navigation.

## Verification

The source stores joint centers in Z-up author coordinates. Each vertex has one rigid influence. Inverse bind matrices convert mesh coordinates to the local rest pose. The gait solver uses two equal leg segments and holds the boot level during stance. The hosted Godot fixture samples both clips at 32 positions each and checks ankles and hands against expected positions. Blender 5.3.0 renders eight phases of the walk from the same exports.

The rigid model checker verifies joint indices, weights, bind matrices, animation channels and loop closure. It rejects bad inputs before packaging. These models target Godot only and are outside the Roblox static-file profile. Soft deformation, retargeting, terrain adaptation and Roblox Studio compatibility are untested. Original Foundry models and motions are CC0 1.0. The generator and validation code retain MIT.
