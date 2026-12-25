"""Build portable CC0 character pilots, independent of the target engine."""
import json
from math import sin, cos, pi, acos, atan2, hypot
from pathlib import Path
from struct import pack
from source import mesh, couriers

root=Path("build/couriers")
root.mkdir(parents=True,exist_ok=True)
rig=couriers.rig
names=list(rig)

def up(p):
    x,y,z=p
    return [x,z,-y]

def pose(t,walking):
    # Solve two 33 cm links to a planted or raised ankle in the sagittal plane.
    height=.734+.015*cos(4*pi*t) if walking else .761+.006*sin(2*pi*t)
    keys={("hips","translation"):[0,height,0]}
    def pitch(name,a):
        keys[name,"rotation"]=[sin(a/2),0,0,cos(a/2)]
    pitch("head",.033*sin(2*pi*t))
    for side,p in (("L",t%1),("R",(t+.5)%1)):
        forward=(.167-.668*p if p<=.5 else -.167*cos(2*pi*(p-.5))) if walking else 0
        lift=.095*sin(2*pi*p)**2 if p>.5 and walking else 0
        down=height-.12-lift
        bend=acos(hypot(down,forward)/.66)
        upper=-atan2(forward,down)-bend
        pitch("thigh"+side,upper)
        pitch("knee"+side,2*bend)
        pitch("boot"+side,-upper-2*bend)
    return keys

def write(slug):
    indices=[]
    couriers.courier(slug=="runner",indices)
    raw,bounds,tris=mesh.export(slug)
    n=int.from_bytes(raw[12:16],"little")
    doc=json.loads(raw[20:20+n])
    data=bytearray(raw[28+n:])
    def field(rows,kind,fmt,limits=False):
        pos=len(data)
        for row in rows:
            data.extend(pack("<"+fmt,*row))
        view=len(doc["bufferViews"])
        doc["bufferViews"].append(dict(buffer=0,byteOffset=pos,byteLength=len(data)-pos))
        acc=dict(bufferView=view,componentType=5121 if fmt=="4B" else 5126,count=len(rows),type=kind)
        if limits:
            acc.update(min=rows[0],max=rows[-1])
        doc["accessors"].append(acc)
        return len(doc["accessors"])-1
    assert len(indices)==3*tris and set(indices)==set(range(len(names)))
    attrs=doc["meshes"][0]["primitives"][0]["attributes"]
    attrs["JOINTS_0"]=field([(i,0,0,0) for i in indices],"VEC4","4B")
    attrs["WEIGHTS_0"]=field([(1,0,0,0)]*len(indices),"VEC4","4f")
    nodes=doc["nodes"]
    nodes[0]["skin"]=0
    doc["scenes"][0]["nodes"].append(1)
    matrices=[]
    for joint,(parent,point) in rig.items():
        translation=up(mesh.sub(point,rig[parent][1])) if parent else up(point)
        node=dict(name=joint,translation=translation)
        children=[i+1 for i,k in enumerate(names) if rig[k][0]==joint]
        if children:
            node.update(children=children)
        nodes.append(node)
        x,y,z=up(point)
        matrices.append([1,0,0,0,0,1,0,0,0,0,1,0,-x,-y,-z,1])
    doc["skins"]=[dict(joints=list(range(1,len(names)+1)),skeleton=1,
                       inverseBindMatrices=field(matrices,"MAT4","16f"))]
    doc["animations"]=[]
    for move in ("idle","walk"):
        samplers=[]
        channels=[]
        time=field([[i/32] for i in range(33)],"SCALAR","f",True)
        poses=[pose(i/32,move=="walk") for i in range(33)]
        for joint,path in poses[0]:
            values=[frame[joint,path] for frame in poses]
            assert all(abs(a-b)<1e-6 for a,b in zip(values[0],values[-1]))
            output=field(values,"VEC4" if path=="rotation" else "VEC3","4f" if path=="rotation" else "3f")
            channels.append(dict(sampler=len(samplers),target=dict(node=names.index(joint)+1,path=path)))
            samplers.append(dict(input=time,output=output,interpolation="LINEAR"))
        doc["animations"].append(dict(name=move,channels=channels,samplers=samplers))
    doc["buffers"][0]["byteLength"]=len(data)
    body=mesh.chunk(b"JSON",json.dumps(doc,separators=(",",":")).encode())+mesh.chunk(b"BIN\0",data)
    (root/(slug+".glb")).write_bytes(pack("<4sII",b"glTF",2,len(body)+12)+body)
    print("Verified",slug,tris,"triangles",len(names),"weighted joints")
for slug in ("runner","clerk"):
    write(slug)
