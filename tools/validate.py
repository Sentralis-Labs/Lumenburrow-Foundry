"""Read the emitted GLB subset independently of the writer."""
import json
import math
import subprocess
import struct
import zlib
from pathlib import Path
from source.mesh import cross, sub, unit


def require(ok, label):
    if not ok:
        raise ValueError(label)


def png(path, size):
    data=Path(path).read_bytes()
    require(data[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack_from('>II',data,16)==size,path)
    offset=8
    while offset<len(data):
        length=struct.unpack_from('>I',data,offset)[0]
        end=offset+8+length
        require(zlib.crc32(data[offset+4:end])==struct.unpack_from('>I',data,end)[0],path)
        offset=end+4
    require(data[-8:-4]==b'IEND',path)


def model(v):
    label=v['file']
    raw=Path(label).read_bytes()
    magic,version,total,n,tag=struct.unpack_from('<4sIII4s',raw)
    require((magic,version,total,tag)==(b'glTF',2,len(raw),b'JSON'),label)
    doc=json.loads(raw[20:20+n])
    binary=raw[28+n:]
    require(struct.unpack_from('<I4s',raw,20+n)==(len(binary),b'BIN\0'),label)
    require(doc['nodes']==[dict(mesh=0,name=v['subcategory'])],label)
    prim=doc['meshes'][0]['primitives']
    require(len(prim)==1 and prim[0]['material']==0 and len(doc['materials'])==1,label)
    require(doc['materials'][0]['pbrMetallicRoughness']==dict(metallicFactor=0,roughnessFactor=.85),label)
    streams=[]
    for attr,fmt in zip(['POSITION','NORMAL','COLOR_0','TEXCOORD_0'],['fff','fff','fff','ff']):
        a=doc['accessors'][prim[0]['attributes'][attr]]
        view=doc['bufferViews'][a['bufferView']]
        start=view['byteOffset']
        rows=list(struct.iter_unpack('<'+fmt,binary[start:start+view['byteLength']]))
        require(len(rows)==a['count']==3*v['triangles'] and a['componentType']==5126,label)
        require(all(math.isfinite(x) for row in rows for x in row),label)
        streams.append(rows)
    pts,norms,colors,uv=streams
    require(all(0<=x<=1 for row in colors+uv for x in row),label)
    for f,bound in zip([min,max],v['bounds_m']):
        require(math.dist([f(axis) for axis in zip(*pts)],bound)<1e-5,label)
    require(v['bounds_m'][0][1]==0 and min(v['dimensions_m'])>0,label)
    for i in range(0,len(pts),3):
        a,b,c=pts[i:i+3]
        normal=unit(cross(sub(b,a),sub(c,a)))
        require(all(math.dist(normal,x)<.0001 for x in norms[i:i+3]),label)
        u,w,t=uv[i:i+3]
        require((w[0]-u[0])*(t[1]-u[1])!=(w[1]-u[1])*(t[0]-u[0]),label)
    cap={'structure':1500,'animal':1100,'vehicle':1000,'food':650,'vegetation':300}.get(v['category'],500)
    require(0<v['triangles']<=cap,label)


def validate(db, base=None):
    changed=None
    if base:
        files=set(subprocess.check_output(
            ['git','diff','--name-only',base,'--'],text=True).splitlines())
        if all(f.startswith(('portable/','previews/')) or f.endswith('.md') for f in files):
            changed=files
    checked=0
    for key,v in db.items():
        if changed is not None and not changed.intersection([v['file'],v['preview']]):
            continue
        checked+=1
        model(v)
        png(v['preview'],(448,448))
    png('previews/market.png',(1440,960))
    print(checked,'assets validated, collection total',sum(v['triangles'] for v in db.values()),'triangles')
