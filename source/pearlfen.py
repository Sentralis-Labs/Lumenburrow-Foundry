"""Pearlfen. Life in the flooded caves."""
from math import tau, cos, sin
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy
palette.extend("372e45 49405c 665575 857894 bca4b0 69bead b4f8cf e2ab94 d46c6e 4c986c".split())
title="Pearlfen   /   Subterranean life"
category="structure"
theme=["cave","fantasy"]
sides=(-1,1)


def tangle():
    for i in sides:
        pot(i*1.154,0,0,[(0,.421),(.827,.351),(1.936,.217),(2.41,.378)],17,7)
        rod((i*1.133,0,1.956),(i*.408,0,2.513),.212,18,7)
    box(0,0,2.513,2.832,.572,.427,17)
    for j in range(9):
        x=(j-4)*.268
        y=-.23+.083*(j%2)
        z=1.951+.081*(j%4)
        rod((x,y,2.692),(x-.188,y-.086,z),.043,25 if j%2 else 14,5)
        rod((x-.178,y-.074,z),(x+.191,y-.09,2.538),.026,25)
        pot(x-.177,y-.074,z-.082,[(0,.027),(.084,.073),(.158,.034)],21,5)


def cups():
    pot(0,0,0,[(0,.411),(.143,.427),(.283,.298)],17,7)
    for j in range(5):
        x=.252*cos(j*tau/5)
        y=.197*sin(j*tau/5)
        z=.353+j*.089
        rod((.69*x,.71*y,.146),(x,y,z),.043,20,6)
        pot(x,y,z-.029,[(0,.044),(.098,.103),(.167,.144)],24,7)
        pot(x,y,z+.135,[(0,.143),(.04,.159)],23,7)
        pot(x,y,z+.175,[(0,.127),(.016,.119)],22,7)


def shelf():
    pot(0,.144,0,[(0,.66),(1.159,.412),(1.489,.284)],17,7)
    for j in range(4):
        x=.203*(-1)**j
        y=-.139
        z=.349+.331*j
        pot(x,y,z,[(0,.352),(.169,.597),(.226,.589)],18+j%3,8)
        for k in range(3):
            pot(x+(k-1)*.218,-.488,z-.131+.043*k,[(0,.009),(.313-.043*k,.083)],20,5)


def pool():
    pot(0,0,0,[(0,1.034),(.176,.961)],17,12)
    pot(0,0,.169,[(0,.957),(.026,.947)],21,12)
    for j in range(11):
        a=tau*j/11
        pot(.932*cos(a),.932*sin(a),.082,[(0,.341),(.18,.297),(.239+.067*(j%3),.178)],16+j%3,6)
    for x,y in [(-.219,-.249),(.264,.037),(-.217,.243)]:
        loft([[(x+u,y+v,z) for u,v in [(-.171,0),(.039,-.091),(.199,0),(.022,.085)]]
              for z in (.177,.231)],8)
        loft([[(x+u,y+v,z) for u,v in [(-.258,-.098),(-.109,0),(-.258,.091)]]
              for z in (.188,.213)],23)


def fan():
    pot(0,0,0,[(0,.571),(.221,.521),(.361,.344)],18,8)
    for j in range(9):
        x=(j-4)*.23
        z=1.729-abs(x)*.911
        loft([[(a+cos(t*tau/5)*r,sin(t*tau/5)*r+y,h) for t in range(5)]
              for a,y,h,r in [(x*.231,0,.226,.073),(x*.771,.084*(j%2),z*.823,.135),(x,.131*(j%2),z,.017)]],21+j%2)


def chimney():
    pot(0,0,0,[(0,.886),(.612,.641),(1.819,.452),(2.38,.739)],17,9)
    for j in range(8):
        a=tau*j/8
        x,y=.619*cos(a),.619*sin(a)
        h=.97+j%3*.257
        pot(x,y,0,[(0,.251),(h,.199),(h+.122,.233)],18+j%2,7)
        pot(x,y,h+.119,[(0,.154),(.011,.137)],16,7)
    pot(0,0,2.316,[(0,.711),(.233,.816)],19,9)
    pot(0,0,2.548,[(0,.64),(.012,.632)],16,9)


items={
    tangle:("Root curtain","hanging roots",None,(0,1.494,0,0)),
    cups:("Lantern cups","fungi cave",None,(-1.144,-1.071,0,0)),
    shelf:("Calcite shelf","crust pools",(1.193,1.565,.832),(2.729,.781,0,-13)),
    pool:("Blind fish pool","fish spring",(2.031,.318,2.031),(1.932,-1.273,0,0)),
    fan:("Mineral fan","crystal spray",(.941,1.307,.526),(-2.784,-1.556,0,17)),
    chimney:("Stone vents","geothermal chimney",(1.334,2.394,1.327),(-2.676,.647,0,0)),
}
proxies={"tangle":[proxy(1.161*i,1.148,0,.732,2.296,.703) for i in sides]+
                  [proxy(0,2.334,0,1.888,.717,.641)]}
route=[(0,2.272),(0,-2.349)]
