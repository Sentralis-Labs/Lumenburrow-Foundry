# Retro Rover Loading Lifts · 0.1.0

[Contact sheet](../showcase/roverlift-v0.1.0-contact-sheet.png) · [Demo](../previews/roverlift/roverlift-v0.1.0-preview.png) · [Catalog](../catalog/roverlift.json) · [Recipe](../source/roverlift.py)

## Foundry Retro · Roads and transportation

Arrange a service bay for parked rovers on a 3 m grid above the 0.18 m floor. Align lift plates with X. Piston, scissor, cage and fork assemblies depict separate loading methods. The collision boxes are solid obstacles, including the gantry.

Set props at 3 m intervals along X with 3.6 m between rows. The demonstration leaves a clear path of at least 1.54 m. These are fictional, static spaceport props.

Original CC0 GLBs use meters, +Y up, ground pivots and vertex colors. Each catalog proxy lists the local center and full dimensions. Convert recipe coordinates (X, depth, elevation) to (X, elevation, −depth) in Godot.

Hosted checks cover connected parts, spacing, aisle and head clearance, Godot 4.8 stable imports, box proxies and a capsule sweep. Blender 5.3.0 renders the pieces and assembly. Roblox Studio compatibility remains untested.
