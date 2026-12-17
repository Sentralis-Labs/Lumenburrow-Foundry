"""Vinebell. Violet wisteria garden."""
title="Vinebell   /   Hanging flowers"
from source.mesh import box,rod,pot,palette,loft
from math import pi,sin,cos
category="vegetation"
theme=["fantasy","medieval"]
palette.extend("312338 58374a 855451 b57659 e6b678 1c4744 326254 629059 9ab556 623786 9152b4 b576d9 daa2e4 f6d4e8".split())


def bells(x,y,z,h,r,c,n=4):
    pot(x,y,z-h,[(0,r*.12),(h*.714,r),(h,r*.81)],c,n)


def tree():
    for s in [-1,1]:
        p=(s*.127,0,0)
        for j in range(1,6):
            x=s*.162*cos(j*1.41)
            y=s*.162*sin(j*1.41)
            q=(x,y,j*.478)
            rod((p[0],p[1],p[2]+(.062 if j==1 else 0)),q,.144,17 if s==1 else 18,3)
            p=q
        rod(p,(s*1.118,0,2.841),.091,18,3)
    pot(0,0,0,[(0,.389),(.318,.267)],17,6)
    for j in range(3):
        x=(j-1)*.998
        z=3.047-.286*abs(j-1)
        pot(x,0,z-.261,[(0,.645),(.373,1.046),(.662,.51)],22+j%2,5)
        for s in [-1,1]:bells(x+s*.256,-.57,z,.685+j%2*.314,.277,26+(j+(s+1)//2)%3,3)


def panel():
    for x in [-.841,.841]:box(x,0,1.135,.08,.099,2.27,18)
    for z in [.48,1.26,2.09]:box(0,0,z,1.784,.101,.077,19)
    rod((-.571,0,.066),(.724,0,2.132),.069,17)
    pot(-.571,0,0,[(0,.176),(.16,.094)],17,4)
    for j in range(5):
        x=-.754+j*.376
        z=2.211-(j%2)*.153
        pot(x,-.055,z-.133,[(0,.396),(.352,.247)],22+j%3,5)
        bells(x,-.247,z,.533+.144*(j%3),.209,26+j%3,4)
    bells(.114,-.105,1.265,.583,.181,25)


def canopy():
    for j in range(3):
        x=(j-1)*.831
        pot(x,0,.873,[(0,.422),(.26,.808),(.459,.471)],21+j,6)
        for i in range(3):
            bells(x+(i-1)*.31,(-.317 if i!=1 else .299),1.016,1.016-.159*((j+i)%3),.247,25+(j+i)%4)


def spray():
    rod((0,0,.06),(0,0,.718),.015,21)
    for j in range(9):
        a=j*2.397
        r=.044+j*.009
        bells(r*.8*cos(a),r*.8*sin(a),.143+j*.063,.143,r,29-j//2)
    for s in [-1,1]:
        rod((0,0,.698),(.215*s,0,.772),.078,23,5)


def standard():
    pot(0,0,0,[(0,.231),(.429,.352),(.503,.349)],18,8)
    pot(0,0,.431,[(0,.379),(.071,.379)],20,8)
    rod((0,0,.461),(0,0,1.494),.071,17,5)
    pot(0,0,1.343,[(0,.523),(.226,.695),(.419,.38)],23,7)
    for j in range(6):
        a=j*pi/3
        bells(.502*cos(a),.502*sin(a),1.467,.317+.192*(j%2),.212,26+j%3)


def petals():
    for j in range(23):
        a=j*2.397
        r=.201*j**.5
        pot(r*cos(a),.64*r*sin(a),0,[(0,.115),(.028+j%3*.013,.086)],25+j%5,4)


items={
    tree:("Wisteria","twisted trunk",(.512,2.372,.512),(-4.3,2.09,0,0)),
    panel:("Climbing vine","training frame",(1.729,2.236,.117),(0,2.09,0,0)),
    canopy:("Hanging canopy","trailing blooms",None,(4.3,2.09,0,0)),
    standard:("Patio standard","terracotta pot",(.576,.522,.576),(-4.3,-2.014,0,0)),
    spray:("Flower spray","pendant raceme",None,(0,-2.014,0,0)),
    petals:("Petal scatter","violet carpet",None,(4.3,-2.014,0,0)),
}
route=[(-6,0),(6,0)]
