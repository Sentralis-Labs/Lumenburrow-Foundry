"""Hosted orthographic review of the emitted vertex colours and placements."""
import json
import struct
from math import sin,cos,radians
import moderngl as gl
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .build import OUT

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
records = json.loads((OUT/"manifest.json").read_text())["assets"]
layout = json.loads((OUT/"layout.json").read_text())
images = OUT/"previews"
images.mkdir(exist_ok=True)


def geometry(path):
    raw = path.read_bytes()
    size = struct.unpack_from("<I",raw,12)[0]
    views = json.loads(raw[20:20+size])["bufferViews"]
    return [np.frombuffer(raw,"<f4",v["byteLength"]//4,28+size+v["byteOffset"]).reshape(-1,3)
            for v in views[:3]]


meshes = {key:geometry(OUT/r["individual"]) for key,r in records.items()}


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
        c = np.vstack([c,np.tile([.43,.56,.32],(len(c),1))])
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
    fb.clear(*([.62,.73,.44] if ground else [.98,.95,.87]))
    vao.render()
    image = Image.frombytes("RGB",fb.size,fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    for obj in (buf,vao,fb):
        obj.release()
    return image.resize((w,h),Image.Resampling.LANCZOS)


sheet = Image.new("RGB",(7*340,130+10*295),"#f9f3df")
draw = ImageDraw.Draw(sheet)
def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",size)

draw.text((32,30),"Cozy Village Starter Kit    /    69 models",fill="#245150",font=font(46))
for i,(key,r) in enumerate(records.items()):
    img = render([(key,0,0,0,0,"","")],640,480)
    img.save(images/(key+".png"))
    x,y = i%7*340,i//7*295+130
    sheet.paste(img.resize((320,240)),(x+10,y))
    draw.text((x+170,y+239),r["name"],fill="#412934",anchor="mt",font=font(19))
    draw.text((x+170,y+265),key,fill="#446660",anchor="mt",font=font(15))
sheet.save(OUT/"inventory.png")

for label,angle,elev in [("village",17,38),("rear",202,32),("interiors",0,72)]:
    rows = layout
    if label=="interiors":
        rows = [r for r in rows if r[0] not in ("lockhouse.roof","lockhouse.gable")]
    img = render(rows,1920,1152,angle,elev,True)
    img.save(OUT/(label+".png"))

# Store thumbnails use only the shipped geometry and the village layout.
# Keep the same linear vertex colours through the lighting pass.
def store_views():
    from PIL import ImageEnhance, ImageFilter

    vertices = []
    for key,x,y,z,angle,label,_ in layout:
        a = radians(angle)
        rot = np.array([[cos(a),0,-sin(a)],[0,1,0],[sin(a),0,cos(a)]])
        p,n,c = meshes[key]
        if label == "threshold":
            p = p * [1,1,.65]
        if key == "village.door":
            p = p * [1.28/1.26,2.115/2.1,1] + [0,.01,0]
        vertices.append(np.hstack([p@rot+[x,y,z],n@rot,c]))
    # The meadow is the native walking surface in the installed demo.
    ground = np.array([[-25,0,-16],[-25,0,16],[25,0,16],[25,0,-16]])
    vertices.append(np.hstack([ground[[0,1,2,0,2,3]],np.tile([0,1,0,.36,.54,.17],(6,1))]))
    stream = ctx.buffer(np.vstack(vertices).astype("f4").tobytes())

    def basis(yaw,pitch):
        a,b = radians(yaw),radians(pitch)
        return np.array([[cos(a),0,-sin(a)],[-sin(a)*sin(b),cos(b),-cos(a)*sin(b)],
                         [-sin(a)*cos(b),-sin(b),-cos(a)*cos(b)]],dtype="f4")

    sun = basis(-35,49)
    light = sun/32
    depth = ctx.depth_texture((4096,4096))
    depth.compare_func = ""
    light_fb = ctx.framebuffer(depth_attachment=depth)
    light_fb.use()
    light_fb.clear(depth=1)
    caster = ctx.program(vertex_shader="""
        #version 330
        in vec3 pos;
        uniform mat3 light;
        void main(){gl_Position=vec4(light*pos,1.);}
    """,fragment_shader="""
        #version 330
        void main(){}
    """)
    caster["light"].write(light.T.tobytes())
    ctx.vertex_array(caster,[(stream,"3f 24x","pos")]).render()
    shader = ctx.program(vertex_shader="""
        #version 330
        in vec3 pos, normal, albedo;
        uniform mat3 camera, light;
        uniform vec3 centre;
        uniform float span;
        out vec3 uv, n, base;
        void main(){
            vec3 p=camera*(pos-centre);
            gl_Position=vec4(2.*p.xy/span,p.z/60.,1.);
            uv=.5+.5*light*pos;
            n=normal;
            base=albedo;
        }
    """,fragment_shader="""
        #version 330
        in vec3 uv,n,base;
        uniform sampler2D shadows;
        uniform vec3 sun;
        out vec4 pixel;
        void main(){
            vec3 N=normalize(n);
            float diffuse=max(dot(N,sun),0.);
            float bias=.00024+.00045*(1.-diffuse);
            float lit=0.;
            for(int i=-2;i<=2;i++) for(int j=-2;j<=2;j++){
                float z=texture(shadows,uv.xy+vec2(i,j)/4096.).r;
                lit+=step(uv.z-bias,z)/25.;
            }
            vec3 ambient=vec3(.61,.68,.81)*(.91+.23*N.y);
            vec3 rgb=base*(ambient+vec3(1.1,.94,.68)*lit*diffuse);
            rgb=rgb/(1.+.26*rgb);
            pixel=vec4(pow(rgb,vec3(1./2.2)),1.);
        }
    """)
    shader["light"].write(light.T.tobytes())
    shader["sun"].value = tuple(-sun[2])
    depth.use(0)
    shader["shadows"].value = 0
    vao = ctx.simple_vertex_array(shader,stream,"pos","normal","albedo")
    fb = ctx.simple_framebuffer((3072,3072))
    target = OUT/"thumbnails"
    target.mkdir(exist_ok=True)
    grid = Image.new("RGB",(512,512))
    shots = [
        ("01-bakery",(-10.4,1,-5.1),-22,32,12.7),
        ("02-market",(8.6,1,-4.8),-24,34,15.5),
        ("03-post-office",(-2.5,1,-4.7),23,32,14.5),
        ("04-village-square",(0,1,-2),13,43,23),
    ]
    for i,(name,centre,yaw,pitch,span) in enumerate(shots):
        fb.use()
        fb.clear(.67,.8,.5,depth=1)
        shader["centre"].value = centre
        shader["span"].value = span
        shader["camera"].write(basis(yaw,pitch).T.tobytes())
        vao.render()
        frame = Image.frombytes("RGB",fb.size,fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        frame = frame.resize((1024,1024),Image.Resampling.LANCZOS)
        frame = ImageEnhance.Contrast(frame).enhance(1.08)
        frame = ImageEnhance.Color(frame).enhance(1.1)
        frame = frame.filter(ImageFilter.UnsharpMask(1.4,70,3))
        frame.save(target/(name+".png"))
        grid.paste(frame.resize((256,256),Image.Resampling.LANCZOS),(256*(i%2),256*(i//2)))
    grid.save(target/"store-size-comparison.png")


store_views()
