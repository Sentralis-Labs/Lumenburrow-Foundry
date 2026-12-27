from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("16151c 292831 41434c 686269 512330 772f3d 9f4050 c36353 694233 925837 b68255 d6aa77 e09d26 efc444 e4d6b8 f8eed7".split())
category="structure"
theme=["theater","stage","scenery"]


def caster(x,y):
    rod((x,y-.077,.119),(x,y+.077,.119),.119,16,10)
    box(x,y,.213,.098,.102,.182,19)

title="Scenery Trucks and Revolves"


def truck():
    for x in (-1.216,1.216):
        for y in (-1.211,1.211):
            caster(x,y)
            box(x,y,.497,.168,.162,.527,18)
            rod((x,y,.331),(x*.461,y,.794),.066,25)
    box(0,0,.781,3,3,.148,17)
    box(0,0,.866,3,3,.068,25)
    for y in (-1.407,1.407):
        box(0,y,.906,2.823,.089,.018,29)


def bearing():
    pot(0,0,0,[(0,1.334),(.231,1.291),(.262,.788)],16,16)
    pot(0,0,.202,[(0,.72),(.46,.715)],18,14)
    pot(0,0,.642,[(0,1.435),(.164,1.435)],17,16)
    box(0,0,.845,3,3,.11,24)


def wings():
    truck()
    for s in (-1,1):
        x=s*.961
        box(x,1.107,1.967,.775,.108,2.158,21)
        for i in range(4):
            pot(x+(i-1.5)*.182,1.054,.873,[(0,.102),(2.179,.104)],20+i%3,6)
        box(x,1.074,2.663,.798,.214,.121,28)


def backdrop():
    truck()
    box(0,1.19,2.129,2.84,.091,2.488,22)
    for x in (-1.292,0,1.292):
        box(x,1.253,2.171,.081,.114,2.583,24)
        rod((x,1.231,2.617),(x,1.432,.838),.047,26)
    for z in (1.157,3.23):
        box(0,1.11,z,2.864,.088,.081,27)


def rostrum():
    truck()
    for i in range(3):
        box(0,.878+i*.24,1.016+.111*i,2.672,.216,.257+.222*i,24+i)
    for x in (-1.215,1.215):
        box(x,1.311,1.478,.13,.126,1.174,16)
    box(0,1.31,2.006,2.711,.118,.139,28)


def gate():
    truck()
    for x in (-1.247,1.247):
        box(x,1.019,2.251,.341,.293,2.718,20)
        for z in (1.134,3.193):
            box(x,1.019,z,.493,.407,.217,28)
    box(0,1.019,3.521,2.947,.419,.38,21)
    for i in range(6):
        box((i-2.5)*.466,.779,3.489,.307,.099,.16,27)


def revolve():
    bearing()
    pot(0,0,.887,[(0,1.457),(.021,1.457)],19,18)
    for i in range(12):
        a=i*tau/12
        pot(1.316*cos(a),1.316*sin(a),.894,[(0,.083),(.021,.083)],29,7)


def prism():
    bearing()
    for x in (-.882,0,.882):
        pot(x,1.109,.866,[(0,.391),(2.254,.391)],21,3)
        pot(x,1.109,3.105,[(0,.404),(.119,.404)],28,3)
        pot(x,1.109,3.182,[(0,.093),(.154,.093)],16,7)


def half():
    bearing()
    for i in range(7):
        x=(i-3)*.393
        y=1.341-.046*(i-3)**2
        box(x,y,1.841,.406,.134,1.923,22-i%3)
        box(x,y,2.846,.414,.152,.11,28)


def tower():
    bearing()
    for x in (-1.188,1.188):
        for y in (-1.127,1.127):
            box(y,x,2.186,.141,.137,2.641,17)
        box(0,x,3.428,2.628,.211,.152,18)
        for i in range(4):
            z=.995+i*.602
            rod((-1.133,x,z),(1.133,x,z+.611),.061,19)
    box(0,0,3.581,2.836,2.588,.197,24)
    box(0,-1.21,3.625,2.914,.237,.163,29)


items={
    backdrop:("Rolling backdrop frame","flat",None,(-4.5,1.5,0,0)),
    gate:("Proscenium truck","portal",None,(-1.5,1.5,0,0)),
    tower:("Revolving scaffold","tower",None,(1.5,1.5,0,0)),
    prism:("Prism scene change","triangles",None,(4.5,1.5,0,0)),
    wings:("Curtain wing truck","drape",None,(-4.5,-1.5,0,0)),
    revolve:("Indexed revolve","markers",None,(-1.5,-1.5,0,0)),
    rostrum:("Tiered rostrum truck","risers",None,(1.5,-1.5,0,0)),
    half:("Curved scene wall","panels",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.45,0,3,.9,3)]
    if fn==tower:
        p.extend([proxy(0,2.213,x,2.32,2.599,.191) for x in (-1.188,1.188)])
        p.append(proxy(0,3.591,0,2.864,.194,2.608))
    elif fn==gate:
        p.extend([proxy(x,2.173,-1.019,.389,2.516,.372) for x in (-1.247,1.247)])
        p.append(proxy(0,3.517,-1.019,2.913,.396,.427))
    elif fn==wings:
        p.extend([proxy(x,1.983,-1.096,.817,2.162,.244) for x in (-.961,.961)])
    elif fn!=revolve:
        h={prism:2.344,half:1.946,rostrum:1.146,backdrop:2.443}[fn]
        p.append(proxy(0,.9+h/2,-1.119,2.732,h,.699))
route=[(-5.898,1.5),(5.898,1.5)]
route_height=1.835
