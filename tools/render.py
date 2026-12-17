"""Run via Blender background mode at repository root."""
import bpy
import sys
from math import radians
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()))
from source.market import layout

if bpy.app.version != (5,3,0):
    raise RuntimeError('Expected Blender 5.3.0')
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.samples=8
s.cycles.use_denoising=True
s.cycles.max_bounces=3
s.world=bpy.data.worlds.new('Sky')
s.world.color=(.52,.63,.79)
s.view_settings.view_transform='Standard'
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
cam.data.type='ORTHO'
bpy.ops.object.light_add(type='SUN')
sun=bpy.context.object
sun.rotation_euler=(.53,-.55,-.12)
sun.data.energy=2.3
sun.data.angle=.19
sun.data.color=(1,.87,.73)
bpy.ops.mesh.primitive_plane_add(size=200)
ground=bpy.context.object
mat=bpy.data.materials.new('Sand')
mat.diffuse_color=(.62,.51,.38,1)
ground.data.materials.append(mat)
ground.location.z=-.003


def render(name, recipe, directory=Path("previews"), sources=None):
    objects=[]
    for key,placements in recipe.items():
        for x,y,z,angle in placements:
            folder = directory if sources and key in sources else Path("portable")
            bpy.ops.import_scene.gltf(filepath=str((folder / (key + ".glb")).resolve()))
            ob=bpy.context.selected_objects[0]
            ob.location=(x,y,z)
            if sources and directory.parent == Path("build"):
                ob.rotation_mode = 'XYZ'
            ob.rotation_euler.z=radians(angle)
            objects.append(ob)
    bpy.context.view_layer.update()
    rot=Vector((-.48,1,-.64)).to_track_quat('-Z','Y')
    cam.rotation_euler=rot.to_euler()
    points=[rot.inverted()@(o.matrix_world@v.co) for o in objects for v in o.data.vertices]
    low,high=[Vector([f(axis) for axis in zip(*points)]) for f in (min,max)]
    cam.location=rot@((low+high)/2+Vector((0,0,24)))
    demo=name == 'market' or name.endswith('-preview')
    s.render.resolution_x=1440 if demo else 448
    s.render.resolution_y=960 if demo else 448
    cam.data.ortho_scale=max(high.x-low.x,(high.y-low.y)*s.render.resolution_x/s.render.resolution_y)*1.2
    s.render.filepath=str((directory / (name+'.png')).resolve())
    bpy.ops.render.render(write_still=True)
    for ob in objects:
        bpy.data.objects.remove(ob,do_unlink=True)


if __name__ == "__main__":
    keys=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else layout
    for key in keys:
        render(key,{key:[(0,0,0,0)]})
    render('market',layout)


    wayside_dir = Path("build/review/wayside")
    if (wayside_dir / "wayside.json").exists():
        from source import wayside
        for slug in wayside.recipes:
            render(slug, {slug: [(0,0,0,0)]}, wayside_dir, wayside.recipes)
        render("wayside-v0.1.0-preview", wayside.layout, wayside_dir, wayside.recipes)

