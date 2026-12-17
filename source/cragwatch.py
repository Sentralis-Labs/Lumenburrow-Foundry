"""Cragwatch. High ridge rescue station."""
from math import sin,cos,tau
from source.mesh import palette,box,rod,pot,loft
from source.collision import box as proxy
palette.extend("24303c 405568 617887 9cb3b5 e6e8d8 853c30 cb4a27 ef7c2a f8bc4c 754439 ab7043 32676f".split())
title="Cragwatch   /   Rescue station"
category="structure"
theme=["modern","mountain"]
sides=(-1,1)


def porch():
    for s in sides:
        x=s*1.244
        for j in range(12):
            box(x,0,.101+j*.2,.963,.236,.192,25+j%2)
        for a in (.784,1.706):
            box(a*s,0,1.205,.134,.331,2.41,25)
        box(x,-.131,1.461,.664,.107,.852,16)
        for a in sides:
            for b in sides:
                box(x+a*.152,-.188,1.461+b*.192,.271,.049,.349,24)
        box(x,-.188,.991,.76,.246,.078,20)
        for j in range(6):
            u=j*.319
            loft([[(s*(u+t*.32),s*v,3.162-.412*(u+t*.32)+h)
                   for t,v in [(0,-.661),(1,-.661),(1,.473),(0,.473)]]
                  for h in (0,.169)],17+j%2)
        rod((0,-.585,3.21),(s*1.931,-.585,2.411),.12,21)
    box(0,0,2.326,3.512,.387,.313,25)
    for j in range(4):
        box(0,0,2.555+.159*j,2.997-.746*j,.171,.162,26)
    box(0,-.237,2.603,.828,.127,.521,22)
    for s in sides:
        rod((0,-.316,2.782),(s*.281,-.316,2.462),.044,20)


def litter():
    for s in sides:
        x=s*.348
        rod((x,-1.184,.263),(x,1.184,.263),.039,18,7)
        for t in sides:
            rod((x,t*.961,.263),(x,t*1.19,.263),.047,16,7)
            box(x,t*.684,.129,.083,.137,.258,17)
        box(x,0,.294,.062,1.893,.119,23)
    box(0,0,.254,.682,1.829,.083,22)
    for t in sides:
        box(0,t*.412,.304,.719,.112,.033,16)
        box(.067,t*.412,.323,.071,.118,.029,19)
    box(0,.738,.336,.521,.263,.083,20)


def line():
    for s in sides:
        box(.607*s,0,.067,.136,.699,.134,17)
        box(.607*s,0,.818,.097,.102,1.636,18)
    box(0,0,1.501,1.52,.129,.123,17)
    for j in range(3):
        for i in range(2):
            def p(k):
                a=k*tau/16
                return ((j-1)*.379+(i-.5)*.056,.171*cos(a),1.031+.561*sin(a))
            for k in range(16):
                rod(p(k),p(k+1),.027,22+j,4)


def locker():
    box(0,0,.876,.884,.484,1.752,17)
    for s in sides:
        x=s*.214
        box(x,-.244,.889,.403,.055,1.677,22)
        for j in range(4):
            box(x,-.275,1.32+j*.071,.263,.023,.023,16)
        box(s*.067,-.292,.838,.037,.061,.221,19)
        box(x,-.276,.359,.398,.016,.099,20)
    box(0,0,1.77,.953,.548,.073,18)


def sock():
    pot(0,0,0,[(0,.338),(.091,.312),(.226,.073),(2.623,.039)],17,8)
    for s in sides:
        rod((0,0,2.296),(.389,0,2.316+s*.226),.016,19,6)
    for i in range(5):
        loft([[(.389+j*.219,(.231-.029*j)*cos(k*tau/10),2.316-j*j*.011+(.231-.029*j)*sin(k*tau/10))
               for k in range(10)] for j in (i,i+1)],22 if i%2==0 else 20)


def sled():
    for s in sides:
        box(.261*s,0,.046,.074,1.91,.092,16)
        rod((.261*s,-.937,.046),(.261*s,-1.18,.317),.048,16)
        box(.371*s,0,.192,.071,1.926,.238,22)
        rod((.369*s,-.925,.194),(.26*s,-1.181,.334),.074,22)
    box(0,0,.118,.714,1.949,.097,23)
    box(0,.922,.19,.721,.072,.241,22)
    for j in range(4):
        box(0,j*.393-.606,.176,.69,.072,.033,16)
    rod((-.26,-1.18,.324),(.26,-1.18,.324),.072,22)


items={
    porch:("Hut entrance","ridge porch",None,(0,2,0,0)),
    litter:("Rescue stretcher","carry handles",(.792,.377,2.382),(-1.663,-.32,0,0)),
    line:("Rope stand","drying coils",(1.371,1.58,.388),(1.682,.684,0,-8)),
    locker:("Supply locker","equipment cabinet",(.901,1.79,.527),(-2.542,1.613,0,19)),
    sock:("Ridge windsock","weather vane",(.297,2.456,.297),(2.746,1.778,0,0)),
    sled:("Rescue toboggan","mountain evacuation",(.813,.323,2.179),(1.441,-1.243,0,9)),
}
proxies={"porch":[proxy(s*1.244,1.192,0,1.066,2.384,.402) for s in sides]+[proxy(0,2.661,0,1.42,.982,.541)]}
route=[(0,2.671),(0,-2.843)]
