"""Violetcut. Amethyst working and inspection underground."""
from source.mesh import box,rod,pot,palette,loft
from math import pi,cos
category="structure"
theme=["cave","fantasy"]
title="Violetcut   /   Crystal workings"
palette.extend("1d1b36 34304f 494460 6c6485 583980 915bc5 b787f7 e4c7ff 433044 815046 b57950 ecb667 287080 75e3da".split())
sides=(-1,1)


def prism(x,y,z,h,r,lean,c=21):
    rings=[]
    for dz,w in ((0,r*.79),(.759,r),(1,.009)):
        t=dz*lean
        rings.append([(x+t+u*w,y+v*w,z+dz*h) for u,v in
                [(-1,0),(-.5,-.86),(.5,-.86),(1,0),(.5,.86),(-.5,.86)]])
    loft(rings,c)


def seam():
    pot(0,0,0,[(0,.884),(.326,.978),(.631,.701)],17,9)
    for j in range(5):
        x=(j-2)*.317
        pot(x,.148,.201,[(0,.377),(.511,.354),(.697,.264)],18+j%2,7)
        prism(x,.163,.656,1.53-.212*abs(j-2),.211,x*.37,20+j%3)
        prism(x,-.279,.533,.614+.192*(j%2),.16,.123*(-1)**j,22-j%2)
    for s in sides:
        pot(.519*s,-.567,.163,[(0,.319),(.288,.342),(.494,.127)],19,6)


def cart():
    for s in sides:
        for t in sides:
            x=.398*s
            z=.224*cos(pi/12)
            rod((x,t*.34,z),(x,t*.494,z),.224,16,12)
            rod((x,t*.45,z),(x,t*.512,z),.146,19,10)
        box(0,s*.39,.716,1.328,.078,.659,25)
        box(.621*s,0,.716,.078,.724,.659,24)
        for t in sides:
            box(.497*t,s*.436,.732,.124,.051,.714,17)
    box(0,0,.381,1.402,.79,.113,17)
    for j in range(4):
        for s in sides:
            prism((j-1.5)*.288,.167*s,.436,.798+.118*((j+s)%3),.162,.031*s,21+j%3)


def lamp():
    pot(0,0,0,[(0,.434),(.128,.399),(.376,.152),(.741,.115)],17,8)
    pot(0,0,.701,[(0,.168),(.127,.392),(.166,.409)],27,10)
    prism(0,0,.864,.977,.24,0,29)
    for s in sides:
        rod((s*.301,0,.842),(s*.316,0,1.51),.035,26,6)
        rod((s*.316,0,1.51),(0,0,1.948),.04,27,6)
    pot(0,0,1.902,[(0,.088),(.16,.012)],27,6)


def bench():
    for s in sides:
        box(.593*s,0,.393,.224,.716,.786,25)
        box(.593*s,0,.087,.292,.806,.174,24)
    box(0,0,.801,1.564,.831,.145,26)
    box(-.261,0,.909,.759,.684,.093,17)
    prism(-.244,.037,.951,.479,.19,-.177)
    box(.443,.072,.956,.397,.187,.191,18)
    rod((.463,.07,.965),(.482,-.391,.965),.047,25,8)
    for j in range(3):
        rod((.221+j*.181,.216,.912),(.239+j*.181,.385,.912),.043,19,6)


def shelf():
    for s in sides:
        box(s*.811,0,.908,.097,.474,1.816,24)
        box(s*.811,0,.092,.173,.582,.184,25)
    for j in range(4):
        z=.161+j*.527
        box(0,0,z,1.632,.409,.082,25)
        if j==3:
            continue
        for k in range(4):
            x=(k-1.5)*.393
            box(x,0,z+.077,.315,.302,.076,17)
            box(x,-.157,z+.071,.156,.027,.061,27)
            prism(x,0,z+.111,.232+.061*((j+k)%3),.087,.036*(-1)**k,20+(j+k)%4)


def grader():
    for s in sides:
        for t in sides:
            h=.712+t*.189
            box(.619*s,.411*t,h/2,.087,.098,h,24)
        rod((.622*s,-.517,.524),(.622*s,.538,.979),.083,25)
    for j in range(11):
        x=(j-5)*.108
        rod((x,-.494,.53),(x,.495,.954),.039,18,6)
    for s in sides:
        box(0,.457*s,.738+s*.19,1.343,.094,.131,26)
    box(0,0,.154,1.219,.817,.069,17)
    for j in range(5):
        prism((j-2)*.169,-.147,.184,.113,.084,.079,21+j%2)


items={
    seam:("Amethyst seam","cave crystal",(1.695,1.662,1.558),(-2.26,1.143,0,0)),
    cart:("Crystal cart","mine tub",(1.359,1.194,.945),(-2.931,-1.198,0,-9)),
    lamp:("Light prism","brass fixture",(.581,1.904,.589),(-1.227,-1.361,0,0)),
    bench:("Splitting bench","hammer plate",(1.538,.885,.821),(3.479,.337,0,-19)),
    shelf:("Specimen shelf","gem display",(1.712,1.791,.488),(1.663,1.186,0,0)),
    grader:("Ore grader","sloped rods",(1.323,.828,1.008),(1.634,-1.253,0,7)),
}
route=[(0,2.203),(0,-2.386)]
