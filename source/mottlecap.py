"""Mottlecap. A taproom grown from forest fungi."""
title="Mottlecap   /   The bole inn"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("382237 542938 703c38 98553d c8874b eeb264 fce493 77283b b8373a de5639 245451 528255 9fbb51".split())
category="structure"
theme=["fantasy","woodland"]


def mushroom(x,y,z,r,c):
    pot(x,y,z,[(0,r*.49),(.117*r,r*.972),(.229*r,r)],21,10)
    pot(x,y,z+.211*r,[(0,r*1.012),(.284*r,.846*r),(.521*r,.508*r),(.626*r,.19*r)],c,10)
    count=12 if r>1 else 4
    for j in range(count):
        a=j*pi*2/count
        d=.747 if j%2 else .498
        p=x+r*cos(a)*d
        q=y+r*sin(a)*d
        pot(p,q,z+(.458 if j%2 else .624)*r,[(0,.144*r),(.168*r,.109*r)],22,4)


def awning():
    for s in [-1,1]:
        pot(s*1.146,.193,0,[(0,.312),(.399,.174),(1.861,.129),(2.384,.298)],20,7)
    mushroom(0,.08,2.167,1.713,24)


def portal():
    for s in [-1,1]:
        pot(s*1.09,0,0,[(0,.39),(.632,.264),(1.918,.204),(2.516,.418)],21,7)
        mushroom(s*1.235,-.194,1.403,.334,25)
    box(0,0,2.482,2.316,.611,.427,18)
    for j in range(5):
        mushroom((j-2)*.551,-.042,2.568,.441+.129*(j%2),23+j%3)


def tap():
    pot(0,0,0,[(0,.763),(.237,.683),(.961,.476)],18,10)
    pot(0,0,.861,[(0,.879),(.123,.854)],20,10)
    pot(0,0,.966,[(0,.649),(.043,.592)],17,10)
    for i in [-1,0,1]:
        x=i*.359
        pot(x,.172,.981,[(0,.118),(.345,.081)],21,7)
        rod((x,-.144,1.241),(x,.195,1.241),.048,16,6)
        mushroom(x,.172,1.273,.136,24+i)


def shelf():
    pot(0,.131,0,[(0,.611),(.416,.369),(2.176,.376),(2.419,.481)],18,8)
    for j in range(4):
        x=(-1)**j*.526
        z=.484+.479*j
        pot(x,-.108,z,[(0,.303),(.154,.595),(.213,.571)],19+j%2,9)
        for i in [-1,0,1]:
            pot(x+i*.226,-.303,z+.206,[(0,.096),(.226,.119),(.329,.044)],23+(i+j)%4,6)


def lamp():
    pot(0,0,0,[(0,.451),(.267,.209),(2.319,.094)],17,8)
    for j in range(5):
        a=j*2*pi/5
        x,y=.693*cos(a),.693*sin(a)
        z=1.564+.21*(j%2)
        rod((0,0,2.261),(x,y,2.221),.051,18,6)
        rod((x,y,2.221),(x,y,z),.022,16)
        pot(x,y,z-.316,[(0,.093),(.164,.188),(.368,.08)],22,7)
        mushroom(x,y,z,.251,24)


def booth():
    pot(0,0,0,[(0,1.023),(.356,.926)],18,10)
    pot(0,0,.32,[(0,.858),(.164,.812)],27,10)
    for j in range(9):
        a=pi*j/8
        x,y=.903*cos(a),.903*sin(a)
        pot(x,y,.102,[(0,.238),(.576+.433*sin(a),.189)],17+j%2,6)
        if j%2==0:
            mushroom(x,y,.652+.433*sin(a),.196,24)


items={
    awning:("Spotted awning","cap shelter",None,(-4.21,2.571,0,0)),
    portal:("Stalk door","taproom entry",None,(0,2.341,0,0)),
    tap:("Hollow counter","mushroom taps",(1.392,1.021,1.367),(3.978,2.02,0,0)),
    shelf:("Bracket bar","shelf fungus",(1.643,2.162,.877),(-4.461,-2.364,0,0)),
    lamp:("Spore chandelier","standing lantern",(.376,2.147,.371),(2.044,-2.317,0,0)),
    booth:("Root booth","round settle",(1.871,.759,1.524),(-1.976,-2.566,0,0)),
}
proxies={
    "awning":[proxy(s*1.146,1.086,-.193,.432,2.172,.434) for s in [-1,1]]+[proxy(0,2.648,-.08,3.15,.946,3.134)],
    "portal":[proxy(s*1.09,1.184,0,.586,2.368,.643) for s in [-1,1]]+[proxy(0,2.537,0,2.416,.547,.692)],
}
route=[(0,-4.671),(0,.782)]
