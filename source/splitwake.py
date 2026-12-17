"""Splitwake. Competition deck with cobalt tile and citrus fittings."""
from source.mesh import box,rod,pot,palette,loft
from math import cos,pi
from source.collision import box as proxy
category="structure"
theme=["urban","modern"]
title="Splitwake   /   Swim meet"
palette.extend("202539 455470 7396b3 b5d8e7 eef9ed 203881 2469cd 2aaed1 048e90 65d9ce f04935 ffb026".split())


def starter():
    box(0,0,.028,.576,.641,.056,17)
    loft([[(-w,y-d,z),(w,y-d,z),(w,y+d,z),(-w,y+d,z)] for w,d,y,z in [(.265,.272,0,.056),(.184,.158,.095,.549),(.273,.317,0,.616)]],20)
    box(0,0,.646,.678,.764,.081,21)
    for i in range(9):
        box(0,(i-4)*.074,.697,.611,.043,.023,22)
    for s in (-1,1):
        rod((.201*s,-.193,.623),(.201*s,-.441,.378),.027,18,8)
    rod((-.231,-.441,.378),(.231,-.441,.378),.023,19,8)
    for y in (.035,.159):
        box(.219,y,.327,.029,.031,.221,21)


def lane():
    rod((-1.6,0,.088),(1.6,0,.088),.026,17,8)
    for j in range(20):
        x=(j-9.5)*.16
        c=26 if j<4 else 20 if j%4==0 else 22
        rod((x-.044,0,.088),(x+.044,0,.088),.081,c,8)
        rod((x-.017,0,.088),(x+.017,0,.088),.088/cos(pi/8),c,8)


def flags():
    for s in (-1,1):
        pot(2*s,0,0,[(0,.207),(.068,.209),(.133,.073)],17)
        rod((s*2,0,.104),(s*2,0,2.841),.043,19,8)
        pot(s*2,0,2.788,[(0,.077),(.138,.063)],26,8)
    def top(x):
        return 2.593+.052*x*x
    for j in range(12):
        x=(j-5.5)/3
        rod((x-1/6,0,top(x-1/6)),(x+1/6,0,top(x+1/6)),.017,17)
        loft([[(x-.151,y,top(x-.151)),(x,y,top(x)-.426),(x+.151,y,top(x+.151))] for y in (.012,-.012)],(22,20,26,27)[j%4])


def highchair():
    for s in (-1,1):
        x=s*.34
        for t in (-1,1):
            box(x,.518*t,.044,.113,.134,.088,17)
            rod((x,.527*t,.068),(x,.224*t,1.575),.037,19,8)
        rod((x,-.223,1.554),(x,.244,1.966),.044,18,8)
    for i in range(5):
        h=.244+.264*i
        box(0,-.492+.052*i,h,.759,.166,.055,22)
    box(0,0,1.552,.781,.558,.098,26)
    box(0,.25,1.843,.749,.085,.512,26)
    for j in range(6):
        box((j-2.5)*.111,.201,1.861,.039,.017,.293,27)


def trolley():
    for s in (-1,1):
        for t in (-1,1):
            x,y=.517*s,.232*t
            rod((x-.035,y,.07391),(x+.035,y,.07391),.08,17,8)
            box(x,y,.414,.047,.047,.623,19)
        box(0,s*.232,.678,1.082,.053,.081,18)
        box(s*.517,0,.689,.059,.51,.069,18)
    box(0,0,.166,1.147,.592,.061,21)
    for j in range(10):
        x=(j-4.5)*.098
        c=(27,24,26,22,25)[j%5]
        box(x,0,.492,.073,.354,.599,c)
        rod((x-.036,0,.786),(x+.036,0,.786),.177,c,10)
        for t in (-1,1):
            box(x,t*.077,.844,.076,.037,.074,16)


def timer():
    for s in (-1,1):
        box(.837*s,0,.058,.234,.733,.116,17)
        box(.837*s,0,.897,.104,.109,1.794,18)
    box(0,0,1.493,2.128,.163,.919,21)
    box(0,-.083,1.493,1.976,.039,.742,16)
    for j,bits in enumerate(["abcdef","abdeg","abcdg","bc"]):
        x=(j-1.5)*.466+(-.058 if j<2 else .058)
        for k,(u,v) in enumerate([(0,1),(1,.5),(1,-.5),(0,-1),(-1,-.5),(-1,.5),(0,0)]):
            if "abcdefg"[k] in bits:
                box(x+u*.139,-.112,1.496+v*.274,.046 if u else .237,.041,.212 if u else .049,27)
    for h in (1.369,1.621):
        box(0,-.119,h,.058,.044,.057,26)


items={
    starter:("Race start block","grip platform",(.619,.684,.691),(-1.226,-.775,0,0)),
    lane:("Lane floats","water marker",None,(-1.968,-1.782,0,0)),
    flags:("Backstroke flags","swim pennant",None,(-1.372,2.124,0,0)),
    highchair:("Lifeguard chair","rescue ladder",(.753,1.962,.884),(2.32,1.097,0,0)),
    trolley:("Kickboard cart","training trolley",(1.112,.876,.534),(1.749,-1.207,0,0)),
    timer:("Pool timer","digital display",(2.048,1.954,.183),(-1.974,.828,0,0)),
}
proxies={"flags":[proxy(s*2,1.393,0,.146,2.786,.149) for s in (-1,1)]+[proxy(0,2.527,0,4,.74,.046)]}
route=[(.06,2.17),(.06,-2.243)]
