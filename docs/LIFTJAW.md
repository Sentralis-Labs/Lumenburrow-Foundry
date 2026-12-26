# Realism Telehandler Articulation Kit · 0.1.0

[Contact sheet](../showcase/liftjaw-v0.1.0-contact-sheet.png) · [Demo](../previews/liftjaw/liftjaw-v0.1.0-preview.png) · [Catalog](../catalog/liftjaw.json) · [Recipe](../source/liftjaw.py)

## Foundry Realism · Roads and transportation

The carrier, pivot arm, telescoping beam, fork carriage, picking basket and lifting hook are separate static meshes. Use the Godot handling rig for synchronized elevation, extension and tool leveling. Individual body boxes are for static placement.

Import the CC0 GLBs in meters, with +Y up, ground pivots and vertex colors. Add the catalog proxy boxes separately using local centers and full sizes. Layout tuples give author X, depth, elevation and yaw in degrees. In Godot use (X, elevation, −depth). Hosted Blender 5.3.0 renders the collection. Godot 4.8 stable checks geometry, proxy centers and a capsule route. No Studio session or release.

## Godot 4.8 handling rig

Download the telehandler-v0.1.0 artifact from the Telehandler rig check and open project.godot. To assemble from source, copy [engines/handler](../engines/handler) into an empty project directory and put the [six GLBs](../portable/liftjaw) in models/liftjaw/.

Use Up and Down to tilt the boom from 0 to 52 degrees. Left and Right retract and extend the inner beam over 2.1 m. Space cycles the fork, platform and hook. The wrist cancels the boom angle to keep the selected tool horizontal. Call pose(degrees, extension, tool) on the root to drive the same mechanism from code. Tool indices 0, 1 and 2 select the fork, platform and hook respectively.

The kinematic example checks tool visibility, pin alignment and level attitude at 675 poses. It provides visual articulation only. Supply gameplay collision and load response separately. The six existing meshes each count once.
