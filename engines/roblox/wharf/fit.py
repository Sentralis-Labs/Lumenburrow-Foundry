"""Render two component fit studies from the existing wharf and market GLBs."""
import hashlib
from pathlib import Path
import json
import struct
from math import sin,cos,radians
import moderngl as gl
import numpy as np
from PIL import Image
OUT = Path('build/wharf-fit')
OUT.mkdir(parents=True, exist_ok=True)

ctx = gl.create_standalone_context(backend="egl")
ctx.enable(gl.DEPTH_TEST)
program = ctx.program(vertex_shader="""
#version 330
in vec3 point;
in vec3 colour;
out vec3 diffuse;
void main(){
    gl_Position = vec4(point,1.);
    diffuse = colour;
}
""",fragment_shader="""
#version 330
in vec3 diffuse;
out vec4 result;
void main(){result=vec4(diffuse,1.);}
""")

def geometry(path):
    raw = path.read_bytes()
    size = struct.unpack_from("<I",raw,12)[0]
    views = json.loads(raw[20:20+size])["bufferViews"]
    return [np.frombuffer(raw,"<f4",v["byteLength"]//4,28+size+v["byteOffset"]).reshape(-1,3)
            for v in views[:3]]



records = {}
meshes = {}
for pack,keys in [("brinehook","pier boat catch nets trap coil"),("brinebell","price counter")]:
    catalog = json.loads(Path(f"catalog/{pack}.json").read_text())
    for key in keys.split():
        item = catalog[f"{pack}.{key}"]
        path = Path(item["file"])
        assert item["license"] == "CC0-1.0"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"]
        records[key] = item
        meshes[key] = geometry(path)


def render(rows, w, h, yaw=26, pitch=26, ground=False):
    positions, colours = [], []
    for key,x,y,z,angle,label,_ in rows:
        a = radians(angle)
        rotation = np.array([[cos(a),0,-sin(a)],[0,1,0],[sin(a),0,cos(a)]])
        p,n,c = meshes[key]
        if label == "threshold":
            p = p * [1,1,.65]
        positions.append(p@rotation+[x,y,z])
        value = .67 + .39*np.clip(n@rotation@[-.48,.78,.39],0,1) + .12*(n@rotation)[:,1]
        colours.append(np.clip(1.055*(c*value[:,None])**(1/2.4)-.055,0,1))
    p = np.concatenate(positions)
    c = np.concatenate(colours)
    if ground:
        shadow = p.copy()
        shadow[:,0] += .36*p[:,1]
        shadow[:,2] -= .27*p[:,1]
        shadow[:,1] = -.001
        p = np.vstack([p,shadow])
        c = np.vstack([c,np.tile([.23,.55,.62],(len(c),1))])
    a,b = radians(yaw),radians(pitch)
    view = p@np.array([[cos(a),0,-sin(a)],[-sin(a)*sin(b),cos(b),-cos(a)*sin(b)],
                       [-sin(a)*cos(b),-sin(b),-cos(a)*cos(b)]]).T
    view -= (view.min(0)+view.max(0))/2
    extent = abs(view).max(0)
    view /= [w,h,1]
    view[:,:2] *= .91/max(extent[0]/w,extent[1]/h)
    view[:,2] /= extent[2]+1
    buf = ctx.buffer(np.hstack([view,c]).astype("f4").tobytes())
    vao = ctx.simple_vertex_array(program,buf,"point","colour")
    fb = ctx.simple_framebuffer((w*2,h*2))
    fb.use()
    fb.clear(*([.38,.72,.76] if ground else [.98,.95,.87]))
    vao.render()
    image = Image.frombytes("RGB",fb.size,fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    for obj in (buf,vao,fb):
        obj.release()
    return image.resize((w,h),Image.Resampling.LANCZOS)



def study(wide):
    # Z points toward shore. Keep the original boat-to-post relationship.
    xs = [-4,-2,0] if wide else [-2,0]
    rows = [("pier",x,0,z) for x in xs for z in (-1,1)]
    rows.append(("boat",1.8,.178,0))
    props = [("trap",0,-1.12),("nets",-2,-1.36)]
    if wide:
        props = [("trap",0,-1.12),("nets",-1.7,-1.36),
                 ("counter",-3.79,-.98),("price",-4.35,.78),("coil",-2,1.1)]
    else:
        props += [("catch",-2,1.05),("coil",-2,-.56)]
    boxes = []
    for _,x,_,z in rows[:-1]:
        deck,*posts = records["pier"]["collision_boxes_m"]
        assert abs(deck["center"][1]+deck["size"][1]/2-.9)<1e-6
        for post in posts:
            cx,_,cz = post["center"]
            w,_,d = post["size"]
            boxes.append(("post",x+cx-w/2,z+cz-d/2,x+cx+w/2,z+cz+d/2))
    for key,x,z in props:
        lo,hi = records[key]["bounds_m"]
        l,b,r,t = x+lo[0],z+lo[2],x+hi[0],z+hi[2]
        assert min(xs)-1<=l<r<=1 and -2<=b<t<=2, key
        for name,x0,z0,x1,z1 in boxes:
            assert r<=x0 or l>=x1 or t<=z0 or b>=z1, (key,name)
        boxes.append((key,l,b,r,t))
        rows.append((key,x,.9,z))
    # Continuous clearance for a 0.8 m wide approach from shore.
    for name,l,b,r,t in boxes:
        assert r<=-.4 or l>=.4 or t<=-.5 or b>=2, name
    return [(*row,0,"","") for row in rows]


report = {"source_ids":sorted(Path(r["file"]).parent.name+"."+key for key,r in records.items()),
          "deck_height_m":.9,"approach_width_m":.8,"studies":{}}
for name,wide in [("landing",False),("fish-market",True)]:
    rows = study(wide)
    report["studies"][name] = {"placements":len(rows),"deck_width_m":6 if wide else 4}
    for camera,yaw,pitch in [("front",28,32),("plan",0,90)]:
        render(rows,1280,960,yaw,pitch,True).save(OUT/f"{name}-{camera}.png")
print(json.dumps(report))
(OUT/"fit.json").write_text(json.dumps(report,indent=2)+"\\n")
