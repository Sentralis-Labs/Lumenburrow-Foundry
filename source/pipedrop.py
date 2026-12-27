"""Vertical Water Connections and Riser Supports. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("24282d 343b40 455057 666e74 979fa2 cad2cb ededdf fff4d3 16385a 28649b 4ca1d4 90c4e1 622423 a83526 db6246 ffd871".split())
theme = ["utility","tunnel","water"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Vertical Water Connections and Riser Supports"

def main():
    rod((-2,0,.84),(2,0,.84),.166,20,10)
    for s in sides:
        x=1.358*s
        box(x,0,.077,.489,.557,.154,18)
        box(x,0,.439,.281,.327,.599,19)
        rod((x-.117,0,.84),(x+.117,0,.84),.203,17,10)
        rod((s*1.798,0,.84),(s*1.944,0,.84),.194,25,10)


def flange(x):
    rod((x-.058,0,.84),(x+.058,0,.84),.292,19,10)
    for i in range(8):
        a=i*tau/8
        y,z=.233*cos(a),.84+.233*sin(a)
        rod((x-.082,y,z),(x+.082,y,z),.026,21,6)

def riser():
    main()
    pot(0,0,.824,[(0,.16),(.679,.16),(.748,.191),(1.389,.191),(1.418,.237),(1.476,.237)],20,10)
    for i in range(3):
        pot(0,0,1.087+i*.13,[(0,.183),(.047,.183)],25,10)


def buried():
    main()
    pot(0,0,0,[(0,.421),(.146,.421),(.18,.237),(.831,.237)],19,10)
    box(0,0,.194,.691,.689,.102,25)
    for s in sides:
        for t in sides:
            pot(.271*s,.271*t,.231,[(0,.053),(.062,.053)],21,6)


def elbow():
    main()
    rod((-.413,0,.84),(-.413,0,1.636),.151,19,10)
    rod((-.413,0,1.569),(.351,0,2.133),.151,20,10)
    rod((.318,0,2.109),(1.103,0,2.109),.151,20,10)
    for x,z in ((-.413,1.57),(.341,2.111)):
        pot(x,0,z-.167,[(0,.126),(.081,.19),(.253,.19),(.334,.126)],24,8)
    rod((.989,0,2.109),(1.127,0,2.109),.191,25,10)


def vent():
    main()
    pot(0,0,.782,[(0,.094),(.484,.094),(.592,.246),(.794,.246),
                   (.934,.107),(1.267,.107)],21,10)
    pot(0,0,1.467,[(0,.261),(.072,.261)],26,10)
    pot(0,0,1.964,[(0,.184),(.083,.184),(.173,.038)],18,10)


def split():
    main()
    for s in sides:
        rod((0,0,.84),(.639*s,0,1.516),.117,20,10)
        pot(.632*s,0,1.432,[(0,.12),(.743,.12),(.768,.17),(.868,.17)],25,8)
    box(0,0,1.75,1.382,.09,.09,18)


def brace():
    main()
    pot(0,0,.836,[(0,.146),(1.464,.146)],20,10)
    for s in sides:
        rod((s*.957,0,.854),(0,0,1.837),.09,18)
        box(.972*s,0,.827,.216,.354,.383,24)
    pot(0,0,1.745,[(0,.191),(.208,.191)],25,10)


def cluster():
    main()
    for i in range(4):
        x=(i-1.5)*.441
        pot(x,0,.781,[(0,.074),(.798,.074),(.865,.109),(1.519,.109)],19+i%2,8)
        pot(x,0,1.212,[(0,.099),(.18,.099)],24+i%3,8)
    box(0,.081,2.117,1.682,.107,.089,17)


def saddle():
    main()
    for s in sides:
        box(s*.492,0,.874,.149,.231,1.748,18)
        box(s*.492,0,.072,.341,.401,.144,16)
    box(0,0,1.729,1.374,.284,.144,19)
    pot(0,0,.798,[(0,.136),(.66,.136),(.699,.222),(.783,.222),(1.502,.16)],26,10)

items = {
    buried: ("Floor collar drop","drop flange",(4,1.035,.817),(-6,1.36,0,0)),
    elbow: ("Offset upper outlet","elbow",(4,2.3,.558),(-2,1.36,0,0)),
    split: ("Forked riser pair","branch risers",(4,2.3,.558),(2,1.36,0,0)),
    vent: ("Expansion air chamber","air vent",(4,2.14,.558),(6,1.36,0,0)),
    riser: ("Banded supply riser","vertical socket",(4,2.3,.558),(-6,-1.36,0,0)),
    cluster: ("Four bore bundle","pipe rack",(4,2.3,.558),(-2,-1.36,0,0)),
    brace: ("Diagonal riser support","brace",(4,2.3,.558),(2,-1.36,0,0)),
    saddle: ("Portal guide connection","guide rack",(4,2.3,.558),(6,-1.36,0,0)),
}
route = [(-7.040,0),(7.040,0)]
