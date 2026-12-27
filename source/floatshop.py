"""Floating Repair Workshops. Original Classic scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "vehicle"
theme = ["harbor","shipyard","marine"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("152537 51473f 876a54 b39471 c6bea6 fbeccc 21384c 325570 f59a30 505d66 9da9aa e35e29".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def deck(n):
    box(0,0,.597,3.965,2.921,.214,S)
    box(0,0,.748,4,1.4,.104,T)
    for s in sides:
        box(0,1.062*s,.74,3.854,.745,.113,H)
        box(0,1.419*s,.693,3.941,.135,.131,C)
        for x in sides:
            box(1.717*x,s*1.417,.701,.253,.161,.139,W)
    for i in range(n):
        y=(i-(n-1)*.5)*2.574/n
        w=1.059/n
        loft([[(x*a,y+b*d,z) for x,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for a,d,z in [(1.499,w*.738,0),(1.899,w,.307),(1.899,w,.511)]],D)

title = "Floating Repair Workshops"

def shed():
    deck(2)
    for x in sides:
        for y in sides:
            box(1.39*x,1.107*y,1.925,.113,.134,2.289,C)
        box(1.393*x,0,3.051,.152,2.732,.149,W)
    for i in range(-3,4):
        box(.454*i,0,3.167,.45,2.819,.131,F if i%2 else S)
    box(0,1.185,1.158,2.814,.473,.747,B)
    box(0,1.143,1.574,2.898,.656,.119,H)
    for x in (-.906,0,.906):
        box(x,1.163,1.695,.436,.38,.137,G)


def anvil():
    deck(3)
    pot(0,1.098,.78,[(0,.366),(.621,.289)],O,8)
    for z in (.808,1.286):
        pot(0,1.098,z,[(0,.349),(.078,.369)],I,8)
    box(0,1.098,1.462,.489,.413,.156,D)
    box(0,1.098,1.652,.288,.231,.254,I)
    box(0,1.098,1.803,.832,.323,.145,B)
    loft([[(x,1.098+y,z) for x,y in [(-.781,-.036),(-.381,-.131),(-.381,.131),(-.781,.036)]]
          for z in (1.762,1.868)],I)
    for x in (-.958,1.048):
        box(x,1.1,.932,.251,.522,.286,C)
        for i in range(3):
            box(x,1.102+(i-1)*.147,1.139,.207,.099,.14,B)


def winch():
    deck(1)
    for s in sides:
        box(s*.576,1.096,1.251,.147,.587,.931,C)
        rod((s*.561,1.081,1.439),(s*.71,1.081,1.439),.16,I,8)
        rod((s*.429,1.081,1.439),(s*.518,1.081,1.439),.354,F,12)
    for i in range(9):
        x=-.437+.097*i
        rod((x,1.081,1.439),(x+.101,1.081,1.439),.273,B if i%2 else I,10)
    rod((.681,1.081,1.439),(.681,1.253,1.855),.057,D)
    rod((.664,1.253,1.855),(.972,1.253,1.855),.068,G,8)


def hose():
    deck(2)
    for x in sides:
        rod((.497*x,1.18,.781),(0,1.18,1.791),.082,B)
    rod((0,1.362,1.601),(0,.823,1.601),.109,I,8)
    for i in range(7):
        y=.853+.068*i
        rod((0,y,1.601),(0,y+.072,1.601),.571 if i in (0,6) else .422,C if i in (0,6) else D,12)
    for i in range(5):
        a=i*pi*.4
        rod((0,.855,1.601),(.496*cos(a),.855,1.601+.496*sin(a)),.061,W)
    bend([(.384,1.111,1.557),(.897,1.11,.883),(1.428,1.11,.838)],.061,D,8)
    rod((1.293,1.11,.847),(1.581,1.11,.856),.084,G)


def spar():
    deck(2)
    for s in sides:
        x=1.153*s
        for y in sides:
            rod((x,1.088+.251*y,.784),(x,1.088-.182*y,1.622),.068,B)
        rod((x,1.159,1.267),(x,.981,1.267),.068,G,8)
    rod((-1.766,1.087,1.541),(1.763,1.087,1.541),.165,T,10)
    for x in (-1.596,-1.466,1.496):
        rod((x,1.087,1.541),(x+.076,1.087,1.541),.183,C,10)


def bender():
    deck(1)
    box(.078,1.117,1.212,1.087,.494,.872,S)
    box(.078,1.11,1.68,1.369,.681,.133,B)
    for x,c in ((-.36,I),(.041,C),(.39,I)):
        pot(x,1.136,1.729,[(0,.162),(.214,.161)],c,10)
        pot(x,1.136,1.929,[(0,.051),(.042,.054)],D,8)
    bend([(-1.392,.919,1.808),(.04,.919,1.808),(.202,1.083,1.808),
          (.362,1.332,1.808),(1.216,1.332,1.808)],.055,W,8)


def drawers():
    deck(3)
    box(0,1.106,1.493,1.853,.601,1.422,S)
    for j in range(4):
        for i in range(4):
            x,z=(i-1.5)*.442,.996+j*.332
            box(x,.817,z,.41,.112,.292,F if i%2 else I)
            box(x,.743,z,.164,.054,.067,C if j==2 else W)
    box(0,1.104,2.247,1.953,.673,.132,B)


def saw():
    deck(2)
    for s in sides:
        box(.763*s,1.09,1.201,.149,.522,.831,I)
    box(0,1.09,1.636,2.178,.728,.141,H)
    rod((0,.997,1.672),(0,1.156,1.672),.367,B,16)
    bend([(-.619,1.282,1.695),(-.619,1.282,2.123),(.289,1.282,2.123)],.069,I)
    box(0,1.079,2.092,.586,.489,.167,C)
    box(.72,.848,1.721,.739,.17,.094,W)


items = {
    shed: ("Covered tool float","canopy",None,(-6,4.58,0,0)),
    anvil: ("Marine anvil float","forge",None,(-2,4.58,0,0)),
    winch: ("Chain winding float","hoist",None,(2,4.58,0,0)),
    hose: ("Hose service float","reel",None,(6,4.58,0,0)),
    spar: ("Spar trestle float","mast",None,(-6,-4.58,0,0)),
    bender: ("Pipe bending float","tube",None,(-2,-4.58,0,0)),
    drawers: ("Spares locker float","storage",None,(2,-4.58,0,0)),
    saw: ("Plank saw float","cutting",None,(6,-4.58,0,0)),
}
proxies = {fn.__name__:[proxy(0,.4,0,4,.8,1.4)] for fn in items}
for fn,w,h in [(anvil,2.398,1.106),(winch,1.884,1.127),(hose,3.151,1.413),
               (spar,3.52,.934),(bender,2.732,1.165),(drawers,1.95,1.501),(saw,2.2,1.389)]:
    proxies[fn.__name__].append(proxy(0,.8+h/2,-1.101,w,h,.772))
proxies["shed"] += [proxy(0,1.174,-1.125,2.895,.749,.618),
                    proxy(0,3.124,0,3.177,.202,2.809)]
proxies["shed"] += [proxy(s*1.39,1.917,1.107*t,.113,2.241,.134) for s in sides for t in sides]
route = [(-7.66,0),(7.66,0)]
route_height = 1.73
