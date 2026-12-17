"""Siltvault. Brick channel sections and access fittings."""
title="Siltvault   /   Undercity"
from source.mesh import palette,box,loft,rod,pot
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("262639 423948 704248 905145 b5684a 796658 b69269 ecc985 19444a 247272 48a793 4c5c55 81835c bc7537 f8ae3f ffe8a4".split())
category="structure"
theme=["medieval","dungeon"]
bank=.54


def run():
    box(0,0,.082,4.46,3,.164,16)
    box(0,0,.207,1.644,2.998,.116,24)
    for s in [-1,1]:
        box(s*1.535,0,.334,1.39,3,.357,17)
        for j in range(5):
            y=.6*(j-2)
            box(s*1.412,y,bank-.069,1.226,.592,.138,21+j%2)
            x=s*(.351+.274*sin(j*5))
            box(x,y,.266,.157,.364,.009,25+j%2)
        for j in range(6):
            for i in range(4):
                box(s*2.119,(i-1.5)*.75,.318+.294*j,.289,.744,.291,18+(i+j)%3)


def tunnel():
    run()
    for i in range(12):
        a=i*pi/12
        b=(i+1)*pi/12
        for j in range(3):
            r=1.964 if j else 1.914
            loft([[(d*cos(t),y,1.925+d*sin(t)) for t,d in [(a,r),(a,2.244),(b,2.244),(b,r)]] for y in [j-.504,j-1.5]],18+(i+j)%3 if j else 22)
    for s in [-1,1]:
        box(s*1.962,0,1.903,.225,3,.171,21)
        for y in [-1.319,1.321]:
            box(s*1.862,y,1.212,.193,.27,1.423,21)


def overflow():
    run()
    for s in [-1,1]:
        for y in [-1.137,1.137]:
            box(s*2.071,y,2.39,.514,.447,1.316,21)
            box(s*2.071,y,3.017,.615,.533,.178,22)
        box(s*2.092,0,2.877,.369,3,.263,20)
    rod((-2.582,0,1.737),(-1.329,0,1.737),.632,27,12)
    rod((-1.481,0,1.737),(-1.278,0,1.737),.739,29,12)
    rod((-1.306,0,1.737),(-1.249,0,1.737),.499,16,12)
    for i in range(10):
        a=i*pi/5
        y=.603*cos(a)
        z=1.737+.603*sin(a)
        rod((-1.298,y,z),(-1.229,y,z),.056,17,6)
    for j in range(5):
        y=.143*(j-2)
        rod((-1.27,y,1.49),(-.444,y,.233),.117,25+j%2,5)

def grate():
    for s in [-1,1]:
        box(s*1.767,0,1.463,.347,.382,2.926,21)
        box(s*1.767,0,2.913,.483,.526,.232,22)
    for i in range(13):
        x=(i-6)*.248
        box(x,0,1.419,.079,.106,2.838,16)
    for z in [.469,1.821,2.791]:
        box(0,0,z,3.371,.189,.148,27)
        for i in range(7):
            rod(((i-3)*.496,-.133,z),((i-3)*.496,0,z),.049,29,6)


def plank():
    for s in [-1,1]:
        box(0,.483*s,.091,1.62,.141,.182,16)
        for t in [-1,1]:
            box(s*.707,t*.478,.51,.068,.069,1.02,27)
        box(0,.479*s,1.023,1.554,.095,.078,29)
    for i in range(7):
        box((i-3)*.229,0,.167,.219,1.079,.091,21+i%2)


def access():
    for s in [-1,1]:
        box(.364*s,0,1.467,.081,.087,2.934,27)
        for j in range(3):
            box(.366*s,.139,.197+j*1.177,.104,.343,.14,29)
    for j in range(9):
        rod((-.363,0,.223+j*.313),(.363,0,.223+j*.313),.057,21,6)
    box(0,.244,3.013,.994,.766,.16,16)
    pot(0,.211,3.059,[(0,.395),(.134,.38)],27,10)
    for i in range(5):
        box((i-2)*.111,.211,3.196,.064,.471-abs(i-2)*.046,.017,16)


def lantern():
    pot(0,0,0,[(0,.273),(.167,.23),(.321,.094)],21,8)
    pot(0,0,.259,[(0,.078),(.802,.069)],27,8)
    pot(0,0,1.036,[(0,.216),(.093,.216)],29,8)
    pot(0,0,1.119,[(0,.173),(.386,.145)],30,8)
    for i in range(6):
        x=.161*cos(i*pi/3)
        y=.161*sin(i*pi/3)
        rod((x,y,1.12),(x,y,1.534),.032,16)
    pot(0,0,1.495,[(0,.237),(.169,.074),(.262,.043)],27,8)


items={
    tunnel:("Brick barrel vault","arched channel",None,(0,1.5,0,0)),
    overflow:("Spill chamber","pipe runoff",None,(0,-1.5,0,0)),
    grate:("Outfall gate","iron grille",(3.818,2.988,.25),(0,3.221,0,0)),
    plank:("Service crossing","footbridge",None,(0,-2.344,.327,0)),
    access:("Sewer ladder","access cover",None,(-1.691,-1.433,.54,90)),
    lantern:("Gas marker","hazard light",(.246,1.565,.239),(-1.207,-2.681,.54,0)),
}
banks=[proxy(s*1.531,.27,0,1.464,bank,3) for s in [-1,1]]
walls=[proxy(s*2.081,1.315,0,.312,1.532,3) for s in [-1,1]]
proxies={
    "tunnel":banks+walls+[proxy(0,3.466,0,3.949,.768,3)],
    "overflow":banks+walls+[proxy(-1.551,1.724,0,.726,1.254,1.278)],
    "plank":[proxy(0,.106,0,1.6,.212,1.056)]+[proxy(0,.654,s*.478,1.497,.829,.082) for s in [-1,1]],
}
route_height=1.457
route=[(1.237,2.704),(1.237,-2.615)]
