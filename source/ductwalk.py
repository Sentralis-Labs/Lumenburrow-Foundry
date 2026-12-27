"""Walkable Utility Galleries. Original Classic scenery."""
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
    for s in sides:
        box(0,.843*s,.157,3.982,.111,.021,G)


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

title = "Walkable Utility Galleries"

def openbay():
    slab()
    for x in sides:
        portal(x*1.718)
    for x in (-1.561,0,1.561):
        for y in sides:
            box(x,y*1.369,.166,.144,.663,.016,F)


def twin():
    slab()
    wall(1)
    for s in sides:
        sidepipes(s,F if s<0 else C)
    for x in (-.922,0,.922):
        box(x,1.753,1.836,.497,.163,.632,O)
        box(x,1.659,1.821,.319,.069,.489,C)


def cables():
    slab()
    for s in sides:
        for x in (-1.203,1.203):
            box(x,1.578*s,1.445,.163,.149,2.598,I)
            for z in (.842,1.526,2.233):
                box(x,1.377*s,z,.147,.566,.123,B)
        for j,z in enumerate((.978,1.664,2.369)):
            for y in (1.191,1.414):
                rod((-2,y*s,z),(2,y*s,z),.095,(S,F,D)[j],8)


def lamps():
    slab()
    for x in (-1.467,0,1.467):
        portal(x)
        box(x,0,2.738,.313,2.159,.127,D)
        box(x,-.14,2.821,.237,1.63,.064,W)
    for s in sides:
        box(0,1.703*s,2.668,3.972,.186,.143,I)


def high():
    slab()
    for s in sides:
        wall(s)
    for x in (-1.336,1.336):
        box(x,0,2.581,.217,3.784,.202,O)
    for j in range(5):
        y=(j-2)*.698
        rod((-2,y,2.866),(2,y,2.866),.223,B,10)
        for x in (-1.341,1.341):
            rod((x-.139,y,2.866),(x+.139,y,2.866),.247,F if j%2 else C,10)


def joint():
    slab()
    for s in sides:
        sidepipes(s,C)
        for i in range(-4,5):
            x=.133*i
            rod((x-.057,1.36*s,1),(x+.057,1.36*s,1),.386,I if i%2 else O,12)
        for x in (-.668,.668):
            rod((x-.059,1.36*s,1),(x+.059,1.36*s,1),.439,C,12)
        for z in (.689,1.319):
            rod((-.745,1.36*s,z),(.745,1.36*s,z),.042,B)


def returnbay():
    slab()
    wall(1)
    for x in (-1.742,-.664,.664,1.742):
        box(x,1.326,.503,.189,.249,.703,O)
    for z in (.941,1.927):
        rod((-2,1.326,z),(2,1.326,z),.151,B,10)
        for x in (-1.231,.038,1.25):
            rod((x-.12,1.326,z),(x+.12,1.326,z),.194,C,10)
    for x in (-1.723,-.519,.519,1.723):
        rod((x,1.326,.948),(x,1.326,1.915),.091,I,8)
    for s in sides:
        box(1.1*s,-1.376,.437,.308,.413,.583,I)
    box(0,-1.376,.806,3.93,.478,.181,D)


def rack():
    slab()
    wall(1)
    for x in (-1.486,-.505,.505,1.486):
        box(x,1.723,1.429,.108,.212,2.593,D)
        for z in (.972,1.622,2.326):
            box(x,1.424,z,.172,.683,.119,B)
            rod((x,1.691,z-.439),(x,1.139,z),.061,F)
    for x in sides:
        box(x*1.121,-1.441,.326,.765,.708,.35,I)


items = {
    openbay: ("Open service bay","mounting",None,(-6,4.67,0,0)),
    twin: ("Paired main gallery","pipes",None,(-2,4.67,0,0)),
    cables: ("Tiered cable gallery","conduit",None,(2,4.67,0,0)),
    lamps: ("Inspection light frames","lighting",None,(6,4.67,0,0)),
    high: ("Overhead pipe bridge","header",None,(-6,-4.67,0,0)),
    joint: ("Expansion joint bay","compensator",None,(-2,-4.67,0,0)),
    returnbay: ("Heat return header","bypass",None,(2,-4.67,0,0)),
    rack: ("Empty bracket gallery","support",None,(6,-4.67,0,0)),
}
proxies = {fn.__name__:[proxy(0,.08,0,4,.16,4)] for fn in items}
ports = {fn.__name__:"EW" for fn in items}
for fn in items:
    boxes=proxies[fn.__name__]
    h={openbay:2.54,twin:2.54,cables:2.59,lamps:2.55,high:2.54,joint:1.31,returnbay:2.54,rack:2.56}[fn]
    boxes.extend(proxy(0,.16+h/2,1.52*s,4,h,.96) for s in sides)
    if fn in (openbay,lamps,high):
        boxes.append(proxy(0,2.658,0,4,.352,2.08))
route = [(-7.626,0),(7.626,0)]
route_height = 1.076
