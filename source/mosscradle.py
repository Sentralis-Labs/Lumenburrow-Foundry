"""Mosscradle. Miniature trees grown over shale, wind and water."""
title="Mosscradle   /   Bonsai"
from source.mesh import box,rod,pot,palette
from math import pi,cos,sin
palette.extend("332632 53403c 725041 966747 324331 526536 768a43 a2af55 375363 577981 abb6ab 9d4f42 bd6c46 d28486 fbc8ad".split())
theme=["nature","garden"]
category="vegetation"


def planter(w,c):
    pot(0,0,0,[(0,w*.636),(.132,w),(.159,w*.976)],c,7)
    pot(0,0,.158,[(0,w*.84),(.017,w*.798)],16,7)


def crown(x,y,z,r,c=21):
    pot(x,y,z,[(0,r*.52),(.371*r,r),(.757*r,r*.669)],c,5)


def fall():
    pot(0,0,0,[(0,.132),(.393,.177),(.427,.183)],24,7)
    pot(0,0,.424,[(0,.154),(.012,.146)],16,6)
    rod((0,0,.414),(.116,0,.629),.044,18,5)
    rod((.109,0,.614),(.339,0,.531),.038,17,5)
    rod((.332,0,.557),(.565,0,.118),.031,18,5)
    for j in range(4):
        crown(.345+.074*j,.028*(-1)**j,.469-.127*j,.161-.011*j,20+j)
    crown(.101,0,.59,.183,21)


def pine():
    planter(.326,27)
    pot(0,0,.153,[(0,.062),(.721,.016)],17,5)
    for i in range(5):
        h=.381+.109*i
        x=(-1)**i*(.218-.027*i)
        rod((0,0,h-.075),(x,0,h),.019,18)
        crown(x,0,h-.024,.196-.017*i,20+i%3)
    crown(0,0,.844,.149,21)


def gale():
    planter(.254,25)
    rod((.12,0,.141),(-.045,0,.437),.061,18,5)
    rod((-.041,0,.418),(-.492,.011,.591),.039,17,5)
    for i in range(3):
        x=-.19*i
        rod((x,0,.424-.32*x),(x-.32,.03*i,.357+.141*i),.021,18)
        crown(x-.336,.042*i,.313+i*.146,.171+i*.016,20+i)
    crown(-.043,0,.432,.182,23)


def copse():
    box(0,0,.047,.927,.436,.094,24)
    box(0,0,.101,.863,.378,.021,16)
    for i in range(5):
        h=[.487,.72,.873,.623,.521][i]
        x=(i-2)*.175
        y=(-1)**i*.073
        rod((x,y,.093),(x*1.16,y,h),.019,18)
        crown(x*1.16,y,h-.039,.166,20+i%3)
        if i%2:
            crown(x,y,h-.173,.17,22)


def shale():
    planter(.349,28)
    pot(0,0,.156,[(0,.216),(.192,.183),(.352,.122)],24,5)
    for i in range(4):
        a=i*pi*.5
        rod((.251*cos(a),.251*sin(a),.161),(.145*cos(a),.145*sin(a),.464),.031,18)
        rod((.145*cos(a),.145*sin(a),.464),(0,0,.547),.028,18)
    rod((0,0,.494),(.162,0,.733),.048,17,5)
    rod((.072,0,.586),(-.221,0,.682),.031,17)
    crown(-.208,0,.635,.226,22)
    crown(.185,0,.701,.26,21)
    crown(.041,-.103,.619,.168,20)


def bloom():
    planter(.275,25)
    pot(0,0,.166,[(0,.044),(.288,.029)],17,5)
    for j in range(4):
        x=(-1)**j*(.286-j*.057)
        y=.083*(j-1.5)
        z=.488+.068*j
        rod((0,0,.352),(x,y,z),.024,18)
        crown(x,y,z-.039,.207,29+j%2)
    crown(.043,-.15,.596,.196,30)


items={
    fall:("Cascade juniper","hanging branch",None,(-1.944,.869,0,0)),
    pine:("Formal pine","upright trunk",None,(.172,.839,0,0)),
    gale:("Wind pine","swept boughs",None,(2.198,.852,0,0)),
    copse:("Forest tray","five trunks",None,(-1.587,-.856,0,0)),
    shale:("Clinging roots","root stone",None,(.164,-.815,0,0)),
    bloom:("Flowering broom","pink canopy",None,(1.912,-.842,0,0)),
}
route=[(-2,0),(2,0)]
