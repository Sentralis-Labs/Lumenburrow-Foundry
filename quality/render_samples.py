"""Render two approved silhouettes via the same CPU camera and materials."""
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.render import render

out = Path("build/reference")
out.mkdir(parents=True, exist_ok=True)
for path in ("portable/handcart.glb", "portable/dunemouth/beetle.glb"):
    slug = Path(path).stem
    shutil.copyfile(path, out/(slug+".glb"))
    render(slug, {slug: [(0,0,0,0)]}, out, {slug})

for angle in (0,90,180,270):
    for index in range(3):
        source = f"barrel-{index}"
        name = source if angle==0 else f"{source}-yaw-{angle}"
        lod = Path("build/reports/lod")
        shutil.copyfile(lod/(source+".glb"),out/(name+".glb"))
        render(name,{name:[(0,0,0,angle)]},out,{name})
        shutil.copyfile(out/(name+".png"),lod/(name+".png"))

# Render all levels with one unchanged perspective projection at the switch distances.
import bpy
from math import radians
from mathutils import Vector
from tools.render import cam, ground, s

ground.hide_render = True
s.render.film_transparent = True
s.render.resolution_x = s.render.resolution_y = 512
s.render.resolution_percentage = 100
s.render.image_settings.color_mode = "RGBA"
cam.data.type = "PERSP"
cam.data.angle = radians(60)
direction = Vector((.48,-1,.64)).normalized()
cam.rotation_euler = (-direction).to_track_quat("-Z","Y").to_euler()
for distance in (8,24):
    cam.location = Vector((0,0,.485))+direction*distance
    for index in range(3):
        path = lod/f"barrel-{index}.glb"
        bpy.ops.import_scene.gltf(filepath=str(path.resolve()))
        ob = bpy.context.selected_objects[0]
        ob.rotation_mode = "XYZ"
        for yaw in (0,90,180,270):
            ob.rotation_euler.z = radians(yaw)
            s.render.filepath = str((lod/f"perspective-{distance}-{yaw}-{index}.png").resolve())
            bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(ob,do_unlink=True)
