"""Check the restricted rigid-character GLB layout. No engine or Studio inference."""
import json
import math
from struct import iter_unpack, unpack_from
from hashlib import sha256
from tools.validate import require
from source.mesh import unit, cross, sub

def verify(raw, record):
    require(sha256(raw).hexdigest()==record["sha256"],"digest")
    require(record["pivot"]=="ground" and record["scale_m"]==1,"units")
    magic,v,length,n,tag=unpack_from("<4sIII4s",raw)
    require((magic,v,length,tag)==(b"glTF",2,len(raw),b"JSON") and n%4==0,"header")
    doc=json.loads(raw[20:20+n])
    data=raw[28+n:]
    require(unpack_from("<I4s",raw,20+n)==(len(data),b"BIN\0"),"binary")
    require(doc["buffers"]==[{"byteLength":len(data)}] and not doc.get("images"),"embedded")
    require(doc["scene"]==0 and doc["scenes"]==[{"nodes":[0,1]}],"roots")
    nodes=doc["nodes"]
    require(len(nodes)==17 and nodes[0]=={"mesh":0,"skin":0,"name":record["subcategory"]},"mesh")
    require(len(doc["skins"])==len(doc["meshes"])==1,"skin count")
    skin=doc["skins"][0]
    require(skin["skeleton"]==1 and skin["joints"]==list(range(1,17)),"joint order")
    used=set()
    def rows(index,kind,count):
        require(type(index) is int and 0<=index<len(doc["accessors"]),"accessor index")
        a=doc["accessors"][index]
        t=a["bufferView"]
        require(type(t) is int and 0<=t<len(doc["bufferViews"]),"view index")
        view=doc["bufferViews"][t]
        fmt={"VEC2":"2f","VEC3":"3f","VEC4":"4f","U8":"4B","SCALAR":"f","MAT4":"16f"}[kind]
        require(view["buffer"]==0 and "byteStride" not in view and not a.get("byteOffset") and
                not a.get("normalized") and "sparse" not in a and a["count"]==count and
                a["type"]==("VEC4" if kind=="U8" else kind) and
                a["componentType"]==(5121 if kind=="U8" else 5126),"accessor shape")
        start=view["byteOffset"]
        end=start+view["byteLength"]
        require(start%4==0 and 0<=start<end<=len(data),"stream bounds")
        items=list(iter_unpack("<"+fmt,data[start:end]))
        require(len(items)==count and all(math.isfinite(x) for row in items for x in row),"stream length or value")
        used.add(index)
        return items

    matrices=rows(skin["inverseBindMatrices"],"MAT4",16)
    parent={1:0}
    world={0:(0,0,0)}
    names=[]
    for i,node in enumerate(nodes[1:],1):
        names.append(node["name"])
        require(i in parent and set(node)<= {"name","translation","children"},"parent")
        world[i]=tuple(a+b for a,b in zip(world[parent[i]],node["translation"],strict=True))
        for child in node.get("children",[]):
            require(i<child<=16 and child not in parent,"hierarchy")
            parent[child]=i
        x,y,z=world[i]
        require(math.dist(matrices[i-1],[1,0,0,0,0,1,0,0,0,0,1,0,-x,-y,-z,1])<1e-5,"inverse bind")
    require(names==["hips","coat","head","parcel"]+[k+s for s in ("L","R")
            for k in ("thigh","knee","boot","arm","elbow","hand")],"joint names")
    prim,=doc["meshes"][0]["primitives"]
    require(prim.get("mode",4)==4 and "indices" not in prim,"triangle list")
    attr=prim["attributes"]
    count=3*record["triangles"]
    require(0<count<=3300,"triangle budget")
    pts=rows(attr["POSITION"],"VEC3",count)
    normals=rows(attr["NORMAL"],"VEC3",count)
    uv=rows(attr["TEXCOORD_0"],"VEC2",count)
    colors=rows(attr["COLOR_0"],"VEC3",count)
    require(all(0<=x<=1 for row in uv+colors for x in row),"UV or color")
    joints=rows(attr["JOINTS_0"],"U8",count)
    weights=rows(attr["WEIGHTS_0"],"VEC4",count)
    require({j[0] for j in joints}==set(range(16)) and all(max(j)<16 for j in joints),"joint index")
    require(all(w==(1.,0.,0.,0.) for w in weights),"rigid influence")
    for i in range(0,count,3):
        a,b,c=pts[i:i+3]
        expected=unit(cross(sub(b,a),sub(c,a)))
        require(len(set(joints[i:i+3]))==1 and all(math.dist(v,expected)<.0001 for v in normals[i:i+3]),"triangle")
        require(uv[i:i+3]==[(0,0),(1,0),(0,1)],"uv")
    bounds=[[op(axis) for axis in zip(*pts)] for op in (min,max)]
    require(all(math.dist(a,b)<1e-5 for a,b in zip(bounds,record["bounds_m"],strict=True)),"bounds")
    require(bounds[0][1]==0 and math.dist(sub(bounds[1],bounds[0]),record["dimensions_m"])<1e-5,"dimensions")
    require([a["name"] for a in doc["animations"]]==["idle","walk"],"clips")
    for motion in doc["animations"]:
        targets=set()
        require(len(motion["channels"])==len(motion["samplers"])==8,"channel count")
        for k,channel in enumerate(motion["channels"]):
            target=channel["target"]
            pair=(target["node"],target["path"])
            targets.add(pair)
            sampler=motion["samplers"][k]
            require(channel["sampler"]==k and sampler["interpolation"]=="LINEAR","sampler")
            require(rows(sampler["input"],"SCALAR",33)==[(j/32,) for j in range(33)],"timing")
            turn=pair[1]=="rotation"
            samples=rows(sampler["output"],"VEC4" if turn else "VEC3",33)
            require(math.dist(samples[0],samples[-1])<1e-5,"open loop")
            if turn:
                require(all(abs(math.hypot(*v)-1)<1e-5 for v in samples),"rotation")
        require(targets=={(1,"translation")}|{(i,"rotation") for i in (3,5,6,7,11,12,13)},"targets")
    require(used==set(range(len(doc["accessors"]))),"unused accessors")
    return dict(file=record["file"],sha256=record["sha256"],dimensions_m=record["dimensions_m"],
                triangles=count//3,proxy_count=0,profile="rigid-courier-v1")
