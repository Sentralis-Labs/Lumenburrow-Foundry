"""Paddygold. Rice paddies and irrigation."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Paddygold   /   Rice terrace"
palette.extend("47303b 724337 996443 c28346 e8bb54 fce68a 48583e 708539 a1b94f bfd266 44878b 84cbbb".split())


categories={"rice":"vegetation","seedlings":"vegetation"}


def pond():
    box(0,0,.097,2.976,2,.194,17)
    for s in [-1,1]:
        box(1.414*s,0,.238,.172,2,.106,18)
        box(1.414*s,0,.302,.155,2,.031,23)
    box(0,0,.211,2.656,2,.052,26)
    for i in range(8):
        box(.857*cos(i*2.3),(i-3.5)*.226,.238,.424+.196*sin(i),.023,.004,27)


def levee():
    for j in range(3):
        for s in [-1,1]:
            x=(j-1)*1.483
            box(x,.382*s,.143,1.483,.764,.286,18+j%2)
            box(x,.382*s,.309,1.483,.764,.046,23)
    for s in [-1,1]:
        box(1.951*s,-1.437*s,.143,.547,1.346,.286,18)
        box(1.951*s,-1.437*s,.31,.547,1.346,.048,23)
    for i in range(7):
        box((i-3)*.632,0,.346,.481,.603,.063,20)


def spill():
    for s in [-1,1]:
        box(.371*s,0,.523,.086,.113,1.046,17)
        box(.371*s,0,.084,.201,.627,.168,17)
    for j in range(5):
        x=(j-2)*.132
        rod((x,-.842,.561),(x,.714,.957),.079,23+j%2,8)
        for i in range(3):
            y=i*.533-.624
            h=.561+(y+.842)*.396/1.556
            rod((x,y,h),(x,y+.057,h+.0145),.086,22,8)
    box(0,0,.709,.862,.204,.116,17)


def seedlings():
    box(0,0,.056,.966,.673,.112,17)
    box(0,0,.12,.897,.607,.046,22)
    for j in range(5):
        for i in range(3):
            x,y=(j-2)*.161,(i-1)*.171
            for s in [-1,1]:
                rod((x,y,.129),(x+.057*s,y,.309+(j%2)*.079),.021,24+j%2,3)


def rice():
    for j in range(5):
        a=j*2*pi/5
        x,y=.061*cos(a),.061*sin(a)
        h=.664+.109*sin(2*a)
        pot(x,y,0,[(0,.013),(h,.015)],23,3)
        for s in (-1,1):
            rod((x,y,.264),(x*4.3,y*3.1+s*.133,h+.029),.032,24,3)
        rod((x,y,h-.024),(x*3,y*3,h+.115),.027,20,3)
        rod((x*3,y*3,h+.115),(x*4.1,y*4.1,h-.051),.046,21,5)


def sled():
    for s in [-1,1]:
        x=.398*s
        box(x,0,.077,.167,1.454,.154,18)
        rod((x,-.669,.089),(x,-1.114,.487),.078,18,6)
    box(0,0,.211,1.174,1.454,.135,17)
    for j in range(4):
        x,y=.277*(-1)**j,.322*(1 if j<2 else -1)
        pot(x,y,.276,[(0,.206),(.463,.273),(.532,.253),(.546,.191)],19,9)
        pot(x,y,.818,[(0,.191),(.071,.124),(.114,.067)],21,8)
        for i in range(3):
            pot(x,y,.396+.133*i,[(0,.237+.016*i),(.049,.245+.016*i)],17,9)
    rod((-.407,-1.071,.449),(.407,-1.071,.449),.059,22,6)


items={
    pond:("Flooded terrace","irrigation bay",(3,.237,2),[(-2.023,y,0,0) for y in [-1,1]]),
    levee:("Switch levee","bund path",(4.449,.332,1.528),(0,4.64,0,0)),
    spill:("Bamboo spillway","flume",(.715,.886,1.411),(-2.91,2.641,0,0)),
    seedlings:("Seedling mat","young shoots",None,[(1.532,.038,0,0),(1.532,-.871,0,0)]),
    rice:("Rice panicles","mature stalks",None,[(-2.023+i*.582,j*.619,.237,0) for i in [-1,0,1] for j in [-2,-1,0,1,2]]),
    sled:("Basket sled","paddy harvest",(1.123,.819,1.461),(1.733,1.579,0,0)),
}
route=[(0,2.436),(0,-3.143)]
