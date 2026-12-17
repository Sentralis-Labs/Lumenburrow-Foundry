"""Shalewind. Stone trails with a right turn."""
from source.mesh import rod,pot,box,loft,palette
from source.collision import box as proxy
from math import cos,sin,tau
palette.extend("424057 57536a 796574 907974 b49983 d4b897 59634c 8a9956 bf7b47 d49f57 417577 71a89a".split())
title="Shalewind   /   High passes"
category="structure"
theme=["mountain","rural"]
sides=(-1,1)


def stair():
    for j in range(6):
        h=(j+1)*.15
        y=j*.4-1
        box(0,y,(h-.076)/2,1.596,.4,h-.076,17+j%2)
        box(0,y,h-.038,1.6,.399,.076,19+j%2)
        for s in sides:
            box(s*.726,y,h+.069,.141,.398,.142,18+j%2)


def corner():
    box(0,0,.41,1.6,1.6,.82,17)
    for i in range(4):
        for j in range(4):
            box(i*.4-.6,j*.4-.6,.86,.394,.394,.08,19+(i+j)%2)
    for j in range(4):
        box(-.72,j*.4-.6,.992,.158,.395,.184,18)
        if j>0:
            box(j*.4-.6,.72,.992,.398,.157,.184,18)
    for x,y in [(-.724,-.681),(-.724,.723),(.681,.723)]:
        box(x,y,1.322,.11,.11,.857,24)
    box(-.724,.022,1.589,.078,1.461,.097,24)
    box(-.018,.723,1.589,1.476,.078,.097,24)


def passing():
    box(0,0,.4,2.4,2.4,.8,17)
    for i in range(4):
        for j in range(4):
            box(i*.6-.9,j*.6-.9,.848,.597,.597,.104,19+(i+j)%2)
    for s in sides:
        box(0,1.103*s,.998,2.382,.189,.196,18)
    for j in range(4):
        pot(.831,.746,.899+.112*j,[(0,.231-j*.039),(.117,.208-j*.039)],17+j%3,7)


def verge():
    for j in range(6):
        x,y=(-1)**j*.129,j*.338-.861
        h=.419+(j*3)%5*.137
        loft([[(x+r*cos(tau*i/6),y+r*sin(tau*i/6),z) for i in range(6)]
              for r,z in [(.35,0),(.286,h*.631),(.131,h)]],16+j%3)
        pot(x-.031,y,h-.043,[(0,.178),(.074,.106)],22+j%2,6)


def wedge():
    loft([[(x*w,y*d,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,w,d in [(0,.478,1.2),(1.412,.214,1.2)]],17)
    for j in range(5):
        for i in range(4):
            box(0,i*.6-.9,.137+j*.282,1.014-.103*j,.588,.271,18+(i+j)%2)


def drain():
    for s in sides:
        box(0,s*.611,.243,1.586,.38,.486,17)
    for i in range(9):
        loft([[(x,r*cos(a),.486+r*sin(a)) for x,r in [(-.809,.421),(.809,.421),(.809,.802),(-.809,.802)]]
              for a in (i*tau/18,(i+1)*tau/18)],18+i%3)
    box(0,0,.042,2.017,.856,.084,26)
    box(0,0,1.302,1.792,1.769,.127,17)


items={
    stair:("Trail stair","six risers",None,(0,-1.2,0,0)),
    corner:("Stepped corner","rail turn",(1.6,.9,1.6),(0,.8,0,0)),
    passing:("Passing bay","cairn lookout",(2.4,.9,2.4),(2,.8,0,0)),
    verge:("Rocky verge","moss scree",(.69,.715,2.018),(1.477,-1.582,0,0)),
    wedge:("Retaining wedge","wall batter",(.819,1.386,2.4),(-1.673,.651,0,0)),
    drain:("Drainage arch","culvert brook",(1.584,1.314,1.574),(-2.141,-1.852,0,0)),
}
proxies={"stair":[proxy(0,(j+1)*.075,1-j*.4,1.6,(j+1)*.15,.4) for j in range(6)]}
route=[(0,2.137),(0,-.8)]
route_height=1.81
