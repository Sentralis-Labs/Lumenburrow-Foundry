"""Flat shaded convex faces. Author in XYZ with Z up, export Y up."""
import json
from math import cos, sin, tau, hypot
from struct import pack

palette = "583133 864432 b76539 e69b56 ffce82 303140 526078 a1abb2 ffe7b4 b52f42 ed5942 146069 27938b 83bd72 526940 ffb638".split()
faces = []


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return y*k-z*j, z*i-x*k, x*j-y*i


def unit(v):
    return tuple(i/hypot(*v) for i in v)


def face(points, color):
    faces.append((list(points), color))


def loft(rings, color):
    face(reversed(rings[0]), color)
    face(rings[-1], color)
    for lo, hi in zip(rings, rings[1:]):
        for i in range(len(lo)):
            face([lo[i-1], lo[i], hi[i], hi[i-1]], color)


def pot(x, y, z, profile, c, n=12):
    loft([[(x+r*cos(i*tau/n), y+r*sin(i*tau/n), z+h)
           for i in range(n)] for h, r in profile], c)


def rod(a, b, r, c, n=4):
    w = unit(sub(b, a))
    u = unit(cross(w, (0, 0, 1) if abs(w[2]) < .95 else (0, 1, 0)))
    v = cross(w, u)
    def point(p, t):
        return tuple(x+r*(i*cos(t)+j*sin(t)) for x,i,j in zip(p,u,v))
    loft([[point(p, (i+.5)*tau/n) for i in range(n)] for p in (a,b)], c)


def box(x, y, z, w, d, h, c):
    loft([[(x+i*w/2, y+j*d/2, z+k*h/2)
           for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]] for k in [-1,1]], c)


def chunk(tag, data):
    data += (b' ' if tag == b'JSON' else bytes(1)) * (-len(data)%4)
    return pack('<I',len(data))+tag+data


def export(name):
    pos, norms, colors, uv = [], [], [], []
    for polygon, c in faces:
        pts = [(round(x,5),round(z,5),round(-y,5)) for x,y,z in polygon]
        rgb = [round((i/255/1.055+.055/1.055)**2.4,6)
               for i in bytes.fromhex(palette[c])]
        for j in range(2,len(pts)):
            a,b,d = pts[0],pts[j-1],pts[j]
            normal = unit(cross(sub(b,a),sub(d,a)))
            pos.extend([a,b,d])
            norms.extend([normal]*3)
            colors.extend([rgb]*3)
            uv.extend([(0,0),(1,0),(0,1)])
    faces.clear()
    binary = bytearray()
    views, access = [], []
    for i, rows in enumerate([pos,norms,colors,uv]):
        start = len(binary)
        for row in rows:
            binary.extend(pack('<'+'f'*len(row),*row))
        views.append(dict(buffer=0,byteOffset=start,byteLength=len(binary)-start,target=34962))
        access.append(dict(bufferView=i,componentType=5126,count=len(pos),type='VEC'+str(len(row))))
    bounds = [[f(axis) for axis in zip(*pos)] for f in (min,max)]
    access[0].update(min=bounds[0],max=bounds[1])
    primitive = dict(attributes=dict(POSITION=0,NORMAL=1,COLOR_0=2,TEXCOORD_0=3),material=0)
    doc = dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],
               nodes=[dict(mesh=0,name=name)],meshes=[dict(primitives=[primitive])],
               materials=[dict(pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.85))],
               buffers=[dict(byteLength=len(binary))],bufferViews=views,accessors=access)
    body = chunk(b'JSON',json.dumps(doc).encode())+chunk(b'BIN\0',binary)
    return pack('<4sII',b'glTF',2,len(body)+12)+body, bounds, len(pos)//3
