"""Stage an isolated, playable Godot project and check all imported resources."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
from math import radians
from foundry import generate,index,digest
from source.market import layout

p=argparse.ArgumentParser()
p.add_argument('engine',type=Path)
p.add_argument('--record',action='store_true')
args=p.parse_args()
exe=args.engine.resolve()
version=subprocess.check_output([exe,'--headless','--version'],text=True).strip()
print(version)
if version!='4.8.stable.official.6b1d9928d':
    raise ValueError('expected Godot 4.8 stable official')

root=Path('build/godot')
shutil.copytree('engines/godot',root,dirs_exist_ok=True)
db=json.loads(index.read_text())
lines=['[gd_scene format=3]']
nodes=['[node name="Market" type="Node3D"]']
results={}


def add_boxes(parent, boxes):
    if not boxes:
        return
    nodes.append(f'[node name="Body" type="StaticBody3D" parent="{parent}"]')
    for i, box in enumerate(boxes):
        uid = f'{parent}_{i}'
        lines.extend([f'[sub_resource type="BoxShape3D" id="{uid}"]',
                      f'size = Vector3{tuple(box["size"])}'])
        nodes.extend([f'[node name="Box{i}" type="CollisionShape3D" parent="{parent}/Body"]',
                      f'position = Vector3{tuple(box["center"])}', f'shape = SubResource("{uid}")'])


resources=[]
for key,v in db.items():
    name=v['subcategory']
    src=Path(v['file'])
    dst=root/src.name
    if not dst.exists() or digest(dst.read_bytes())!=v['sha256']:
        shutil.copyfile(src,dst)
    if digest(src.read_bytes())!=v['sha256']:
        raise ValueError(src)
    results[v['sha256']]=['godot-3d/'+version]
    resources.append(f'[ext_resource type="PackedScene" path="res://{src.name}" id="{name}"]')
    for j,(x,y,z,a) in enumerate(layout[name]):
        nodes.extend([f'[node name="{name}{j}" parent="." instance=ExtResource("{name}")]',
                      f'position = Vector3({x},{z},{-y})',f'rotation = Vector3(0,{radians(a)},0)'])
        add_boxes(f'{name}{j}', v['collision_boxes_m'])
lines[1:1] = resources
nodes.append('[node name="Floor" type="Node3D" parent="."]')
add_boxes('Floor', [dict(center=[0,-.1,0], size=[22,.2,16])])
nodes.append("""
[node name="Daylight" type="WorldEnvironment" parent="."]
environment = SubResource("sky")

[node name="Sun" type="DirectionalLight3D" parent="."]
rotation_degrees = Vector3(-48,-30,0)
shadow_enabled = true
directional_shadow_max_distance = 22.0
light_color = Color(1, 0.94, 0.86, 1)
light_energy = 0.78

[node name="Camera" type="Camera3D" parent="."]
position = Vector3(4.5,7.32,10)
rotation_degrees = Vector3(-26,25.64,0)
projection = 1
size = 7.4
current = true

[node name="Ground" type="MeshInstance3D" parent="."]
position = Vector3(0,0,0)
mesh = SubResource("ground")
""")
lines.append("""
[sub_resource type="Environment" id="sky"]
ambient_light_source = 2
ambient_light_color = Color(0.88, 0.94, 1, 1)
ambient_light_energy = 0.48

[sub_resource type="StandardMaterial3D" id="sand"]
albedo_color = Color(0.75, 0.69, 0.61, 1)

[sub_resource type="PlaneMesh" id="ground"]
material = SubResource("sand")
size = Vector2(60,60)
""")
(root/'market.tscn').write_text('\n'.join(lines+nodes)+'\n')
for flags in [['--import'],['--script','check.gd']]:
    run=subprocess.run([exe,'--headless','--path',root,'--log-file','user.log',*flags],
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
    print(run.stdout)
    run.check_returncode()
    if 'ERROR:' in run.stdout:
        raise ValueError('Godot reported errors')
if args.record:
    Path('catalog/tested.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
    generate(False)
