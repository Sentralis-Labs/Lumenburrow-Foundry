"""Utility Gallery Bends and Access. Original Classic scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["gallery","pipe","service"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("222837 383d47 5c5149 9a8354 deb146 e7e6d5 274664 3982be edb132 626976 a6b1b8 b73635".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def slab():
    box(0,0,.08,4,4,.16,O)


def wall(s):
    box(0,1.902*s,1.42,3.993,.196,2.562,I)
    box(0,1.786*s,.326,3.952,.117,.351,D)


def portal(x):
    for s in sides:
        box(x,s*1.714,1.402,.217,.247,2.519,O)
        box(x,s*1.693,1.405,.255,.276,.214,G)
    box(x,0,2.611,.231,3.612,.239,B)


def sidepipes(s,c):
    y=1.36*s
    rod((-2,y,1),(2,y,1),.241,B,10)
    for x in (-1.233,1.233):
        rod((x-.112,y,1),(x+.112,y,1),.277,c,10)
        box(x,y,.472,.214,.327,.673,O)

title = "Utility Gallery Bends and Access"

def endwall(x):
    box(x,0,1.391,.191,3.619,2.523,I)
    for i in range(4):
        box(x-(.098 if x>0 else -.098),-1.318+i*.88,1.403,.152,.177,2.513,O)


def pier(x,y):
    box(x,y,1.469,.438,.438,2.662,O)
    for z in (.382,1.499,2.409):
        box(x,y,z,.488,.489,.187,G if z==1.499 else I)


def elbow():
    slab()
    wall(1)
    endwall(-1.891)
    pier(1.496,-1.486)
    bend([(1.996,1.296,1),(-1.312,1.296,1),(-1.312,-1.996,1)],.211,B,10)
    for x in (1.531,-1.289):
        box(x,1.304,.563,.238,.357,.851,F)
    box(-1.314,-1.231,.586,.285,.249,.868,F)


def sweep():
    slab()
    pier(1.488,-1.462)
    for i in range(6):
        t=i*pi/10
        box(-.46-1.116*sin(t),.46+1.116*cos(t),1.034,.304,.313,1.798,I)
    for z in (.799,1.681):
        pts=[(1.998,1.539,z)]+[(-.46-1.079*sin(i*pi/10),.46+1.079*cos(i*pi/10),z) for i in range(6)]+[(-1.539,-1.991,z)]
        bend(pts,.116,C,8)


def tee():
    slab()
    wall(1)
    for s in sides:
        pier(1.376*s,-1.523)
        box(1.376*s,1.451,1.419,.277,.819,2.56,O)
        box(1.373*s,0,2.636,.274,3.14,.214,B)
    box(0,-1.529,2.646,2.875,.246,.251,D)
    for i in range(-3,4):
        box(i*.261,-1.673,2.644,.154,.084,.152,G)


def cross():
    slab()
    for s in sides:
        for t in sides:
            pier(1.523*s,1.523*t)
        box(1.527*s,0,2.713,.184,3.318,.231,B)
        box(0,1.527*s,2.712,3.318,.184,.227,B)
        rod((-2,.322*s,2.966),(2,.322*s,2.966),.202,F,10)
        rod((.347*s,-2,3.302),(.347*s,2,3.302),.201,C,10)


def gate():
    slab()
    for s in sides:
        box(0,1.389*s,1.404,.536,.998,2.528,D)
        for i in range(4):
            box(0,(.87+.244*i)*s,1.405,.593,.201,2.437,F)
        box(0,.827*s,1.442,.689,.116,1.031,G)
    box(0,0,2.711,.733,3.721,.412,I)
    for x in sides:
        box(x*.371,0,2.708,.069,1.131,.143,C)


def overhead():
    slab()
    for s in sides:
        for x in sides:
            box(x*1.041,1.414*s,1.372,.203,.371,2.451,O)
        box(0,s*1.639,2.656,2.44,.338,.226,B)
    box(0,0,2.616,2.29,3.987,.241,I)
    for x in sides:
        for j in range(6):
            box(x*1.089,(j-2.5)*.688,3.031,.085,.081,.613,B)
        box(x*1.087,0,3.304,.09,3.997,.092,G)


def alcove():
    slab()
    wall(1)
    for s in sides:
        box(1.142*s,1.369,1.341,.274,1.009,2.389,O)
        rod((1.132*s,1.228,2.391),(.602*s,1.214,2.711),.108,B)
    box(0,1.388,2.694,2.768,1.098,.197,I)
    box(0,1.638,1.347,1.447,.386,.93,S)
    for x in (-.432,0,.432):
        box(x,1.401,1.379,.311,.166,.518,B)
        stud(x,1.321,1.223,.068)


def ladder():
    slab()
    wall(1)
    for s in sides:
        box(1.891*s,0,1.388,.195,3.626,2.512,I)
        box(.412*s,1.529,1.527,.099,.126,2.768,G)
        for z in (.473,2.319):
            box(.411*s,1.723,z,.113,.504,.118,D)
    for i in range(9):
        box(0,1.524,.418+i*.269,.817,.136,.064,B)


items = {
    elbow: ("Square water elbow","turn",None,(-6,4.67,0,0)),
    sweep: ("Swept heat corner","bend",None,(-2,4.67,0,0)),
    tee: ("Three way gallery","junction",None,(2,4.67,0,0)),
    cross: ("Grade separated headers","crossing",None,(6,4.67,0,0)),
    gate: ("Open isolation gate","access",None,(-6,-4.67,0,0)),
    overhead: ("Service overpass","bridge",None,(-2,-4.67,0,0)),
    alcove: ("Inspection recess","bay",None,(2,-4.67,0,0)),
    ladder: ("Ladder terminus","end",None,(6,-4.67,0,0)),
}
proxies = {fn.__name__:[proxy(0,.08,0,4,.16,4)] for fn in items}
ports = dict(elbow="ES",sweep="ES",tee="WES",cross="WENS",gate="WE",overhead="WE",alcove="WE",ladder="S")
for fn in items:
    boxes=proxies[fn.__name__]
    for x in sides:
        for y in sides:
            if fn in (cross,tee,elbow,sweep) and (fn==cross or y<0 and (fn==tee or x>0)):
                boxes.append(proxy(1.486*x,1.467,-1.489*y,.541,2.606,.541))
    if fn in (elbow,sweep,tee):
        boxes.append(proxy(0,1.405,-1.552,3.96,2.49,.761))
    if fn in (elbow,sweep):
        boxes.append(proxy(-1.579,1.405,0,.811,2.49,3.938))
    if fn in (ladder,alcove):
        boxes.append(proxy(0,1.405,-1.883,3.921,2.49,.211))
    if fn==ladder:
        boxes.extend(proxy(1.891*s,1.391,0,.195,2.512,3.626) for s in sides)
        boxes.append(proxy(0,1.528,-1.531,.937,2.721,.128))
    if fn in (gate,overhead):
        boxes.extend(proxy(0,1.391,1.391*s,.65 if fn==gate else 2.326,2.459,1.133) for s in sides)
    if fn==alcove:
        boxes.extend(proxy(1.143*s,1.33,-1.351,.261,2.33,.976) for s in sides)
        boxes.append(proxy(0,1.343,-1.575,1.45,.936,.428))
    if fn in (tee,cross,gate,overhead,alcove):
        boxes.append(proxy(0,2.667,0,.733 if fn==gate else 2.28,.302,2.684))
route = [(-7.626,0),(7.626,0)]
route_height = 1.076
