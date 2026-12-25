"""Render both couriers at fixed gait phases with the shared Blender setup."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()))
from tools.render import s, cam

root=Path("build/couriers")
s.render.fps=24
for slug,x in (("runner",-0.55),("clerk",0.55)):
    old=set(s.objects)
    bpy.ops.import_scene.gltf(filepath=str((root/(slug+".glb")).resolve()))
    added=set(s.objects)-old
    for o in added:
        if o.type=="MESH":
            o.name=slug+"_body"
    arm,=[o for o in added if o.type=="ARMATURE"]
    assert len(arm.data.bones)==16
    anim=arm.animation_data
    print("Clips",slug,[track.name for track in anim.nla_tracks])
    walk,=[strip for track in anim.nla_tracks for strip in track.strips if "walk" in track.name.lower()]
    anim.use_nla=False
    anim.action=walk.action
    if hasattr(walk,"action_slot"):
        anim.action_slot=walk.action_slot
    for o in added:
        if not o.parent:
            o.location.x+=x
cam.location=(3.95,-7.3,2.73)
cam.rotation_euler=(Vector((0,0,.9))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=2.72
s.render.resolution_x=512
s.render.resolution_y=448
s.cycles.samples=5
for i in range(8):
    s.frame_set(i*3)
    s.render.filepath=str((root/f"phase{i}.png").resolve())
    bpy.ops.render.render(write_still=True)

# Render isolated first walk poses at the standard catalog size.
s.frame_set(0)
for slug,x in (("runner",-0.55),("clerk",0.55)):
    for o in s.objects:
        if o.type=="MESH" and o.name.startswith(("runner","clerk")):
            o.hide_render=not o.name.startswith(slug)
    cam.location=(x+2.2,-7.3,2.85)
    cam.rotation_euler=(Vector((x,0,.9))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=2.25
    s.render.resolution_x=s.render.resolution_y=448
    s.render.filepath=str((root/f"{slug}.png").resolve())
    bpy.ops.render.render(write_still=True)
