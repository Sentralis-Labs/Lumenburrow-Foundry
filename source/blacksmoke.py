from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("14142f 292750 434578 7670a3 889ed6 9dfff6 12b0bd 236494 7b2447 bc345c ff5c58 ff994e ffde79 fff5c4 b84284 ff91c9".split())
theme=["stylized","abyss","vent"]


title="Stylized Hydrothermal Vent Field"
category="structure"


def floorstone(r):
    pot(0,0,0,[(0,r*.88),(.147,r),(.281,r*.785)],17,9)
    pot(0,0,.224,[(0,r*.818),(.104,r*.764),(.197,r*.56)],18,8)


def stack(x,y,z,r,h,c,n=7):
    pot(x,y,z,[(0,r*1.17),(h*.31,r*.9),(h*.67,r*.55),(h*.9,r*.81)],17,n)
    pot(x,y,z+h*.85,[(0,r*.73),(.076*h,r*.94),(.15*h,r*.76)],c,n)
    pot(x,y,z+h*.973,[(0,r*.6),(h*.041,r*.54)],16,n)


def spire():
    floorstone(.976)
    stack(0,0,.328,.542,2.813,22,9)
    for j in range(7):
        t=2*pi*j/7
        stack(.471*cos(t),.471*sin(t),.276,.173,.541+.177*(j%3),23,5)


def twins():
    floorstone(1.164)
    for s in (-1,1):
        stack(s*.411,0,.312,.476,2.356+s*.46,27)
    for j in range(3):
        pot(0,0,.422+j*.333,[(0,.399),(.136,.441),(.242,.234)],24,6)


def basin():
    floorstone(1.288)
    pot(0,0,.35,[(0,.62),(.322,.923),(.591,1.124)],23,10)
    pot(0,0,.889,[(0,1.095),(.093,.993)],22,10)
    pot(0,0,.956,[(0,.875),(.057,.842)],16,10)
    for j in range(5):
        t=j*pi*.4
        stack(.63*cos(t),.63*sin(t),.986,.152,.244+j*.052,21,6)


def ledges():
    floorstone(.943)
    stack(0,0,.332,.53,1.947,30)
    for j in range(5):
        t=j*2.43
        pot(.382*cos(t),.382*sin(t),.553+j*.292,[(0,.296),(.114,.57-j*.029),(.197,.489-j*.028)],31 if j%2 else 30,8)


def fork():
    floorstone(.884)
    stack(0,0,.336,.432,2.941,28)
    for s in (-1,1):
        z=1.376+.31*s
        rod((0,0,.712),(s*.706,0,z),.262,18,7)
        stack(s*.682,0,z-.118,.256,.914,26)


def crown():
    floorstone(1.217)
    for j in range(8):
        t=j*pi/4
        stack(.647*cos(t),.647*sin(t),.259,.234,1.048+.29*cos(t)+.175*(j%2),22)
    stack(0,0,.339,.384,1.823,21)


items={
    spire:("Blue smoker","spire",(1.041,3.18,1.035),(-3.41,2.482,0,0)),
    twins:("Sulfur twins","twins",(1.722,3.14,.919),(0,2.482,0,0)),
    basin:("Brine basin","basin",(1.874,1.01,1.874),(3.41,2.482,0,0)),
    ledges:("Manganese shelves","ledge",(1.165,2.301,1.156),(-3.41,-2.482,0,0)),
    fork:("Thermal trident","fork",(.91,3.317,.91),(0,-2.482,0,0)),
    crown:("Chimney colony","ring",(1.588,2.182,1.588),(3.41,-2.482,0,0)),
}
route=[(-5.453,0),(5.453,0)]
