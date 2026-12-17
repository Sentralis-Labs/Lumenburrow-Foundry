"""Twistfen. Bark-edged trunk crossing with matching root steps."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,tau
category="structure"
theme=["forest","fantasy"]
title="Twistfen   /   Thorn trail"
palette.extend("2f3348 484c5b 73687a 988994 463034 6c4040 995542 255653 4a7754 91b155 ecc979 ff9b52 3d9591 7bf0be".split())


def spiral():
    for j in range(3):
        rings=[]
        for i in range(12):
            a=i*.578+j*tau/3
            r=.197-.008*i
            d=.341-.019*i
            rings.append([(d*cos(a)+r*cos(k*tau/6),d*sin(a)+r*sin(k*tau/6),i*.31) for k in range(6)])
        loft(rings,20+j)
        x,y=.91*cos(a),.91*sin(a)
        rod((0,0,2.524),(x,y,3.432),.12,21,6)
        pot(x,y,3.162,[(0,.563),(.427,.797),(.992,.107)],23+j,8)
    pot(0,0,3.324,[(0,.722),(.938,.952),(1.813,.062)],24,9)


def bridge():
    def ring(y):
        return [(x,y,z) for x,z in [(-.797,.23),(-.706,.534),(.706,.534),(.797,.23),(.353,0),(-.353,0)]]
    loft([ring(-2.096),ring(2.096)],21)
    for s in (-1,1):
        for i in range(9):
            y=(i-4)*.452
            pot(s*.667,y,.481,[(0,.189),(.091,.194),(.144+.046*(i%3),.079)],23+i%3,7)
        rod((s*.783,-.814,.264),(s*1.071,-.613,.628),.093,20,6)
        rod((s*.783,1.214,.264),(s*1.103,1.016,.739),.13,20,6)
    for j in range(4):
        box((j-1.5)*.237,0,.536,.229,4.192,.02,22 if j%2 else 21)


def roots():
    for j in range(3):
        y=(j-1)*.406
        h=.182*(j+1)
        box(0,y,h/2,1.392,.406,h,21)
        for s in (-1,1):
            rod((.636*s,y-.159,h-.054),(.676*s,y+.214,h-.038),.114,20,8)
        box(0,y,h-.013,.997,.402,.0262,22)


def split():
    for s in (-1,1):
        pot(.263*s,0,0,[(0,.361),(.191,.303),(.689+.132*s,.246)],20,7)
        pot(.263*s,0,.687+.132*s,[(0,.213),(.026,.209)],26,7)
        rod((s*.281,.026,.31),(s*.493,.09,.922+.112*s),.104,21,5)
    pot(0,.131,.119,[(0,.173),(.169,.198),(.322,.098)],23,6)


def thorns():
    for j in range(7):
        x=(j-3)*.314
        pot(x,0,0,[(0,.164),(.173,.122)],20,6)
        for s in (-1,1):
            rod((x,0,.144),(x+s*.284,.084*s,1.179),.067,21,6)
            for i in range(3):
                a=x+s*(.053+.071*i)
                rod((a,s*.043,.348+i*.26),(a-s*.218,-.137,.538+i*.26),.042,26,5)
        pot(x,0,.754,[(0,.241),(.411,.285),(.673,.131)],23+j%3,6)


def berries():
    for i in range(6):
        x=(i-2.5)*.258
        h=.881+.286*sin(i)
        pot(x,0,0,[(0,.141),(.239,.214),(.42,.172)],24,6)
        rod((x,0,.278),(x+.114,.078,h),.039,23,6)
        pot(x+.106,.063,h-.112,[(0,.177),(.146,.219),(.328,.068)],25,6)
        for j in range(3):
            pot(x+j*.077,-.131,h-.143+.052*(j%2),[(0,.038),(.049,.072),(.108,.033)],27+j%2,5)


items={
    bridge:("Trunk crossing","bark moss", (1.403,.546,4.192),(0,0,0,0)),
    roots:("Root risers","stairs wood",None,[(0,-2.705,0,0),(0,2.705,0,180)]),
    spiral:("Spiral tree","braided trunk",(.853,3.3,.861),(-2.404,1.623,0,0)),
    split:("Cleft stump","split tree",(.922,.693,.583),(-1.934,-.766,0,0)),
    thorns:("Thorn barrier","briar hedge",(2.149,1.239,.434),(2.391,1.331,0,0)),
    berries:("Berry tangle","fruit vine",(1.491,.873,.353),(2.152,-1.384,0,0)),
}
proxies={"roots":[proxy(0,(j+1)*.091,(1-j)*.406,1.392,(j+1)*.182,.406) for j in range(3)]}
route_height=1.462
route=[(0,2.221),(0,-2.221)]
