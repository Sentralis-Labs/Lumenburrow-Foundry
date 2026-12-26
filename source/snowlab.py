from source.mesh import box,rod,pot,palette
from math import sin,cos,pi
palette.extend("202a32 405361 617786 93a8b6 c7d5db ecf3f3 9c361c d35721 e99030 fcc056 214051 497386".split())
theme=["realism","alpine","weather"]
category="structure"

from source.collision import box as proxy

title="Realism Alpine Weather Station Modules"


def frame():
    for s in (-1,1):
        box(s*1.411,0,1.5,.178,.364,3,18)
        for z in (.24,2.631):
            box(s*1.411,0,z,.174,.411,.093,17)
    box(0,0,2.676,2.704,.295,.648,20)
    box(0,-.156,2.664,2.683,.061,.263,23)
    box(0,-.182,2.814,2.679,.031,.037,24)


def entrance():
    frame()
    for s in (-1,1):
        box(s*1.027,0,1.181,.65,.314,2.362,19)
        box(s*.761,-.161,1.168,.118,.089,2.336,17)
        for z in (.536,1.776):
            box(s*1.07,-.167,z,.328,.027,.065,20)
    box(0,-.218,2.436,1.81,.458,.103,17)
    box(0,-.243,2.371,.687,.123,.052,25)


def insulated():
    frame()
    box(0,0,1.18,2.677,.241,2.36,18)
    for i in range(6):
        box((i-2.5)*.441,-.121,1.19,.433,.063,2.32,20)
    box(0,-.156,.158,2.674,.066,.274,17)
    for i in range(11):
        rod(((i-5)*.249,-.18,.169),((i-5)*.249,-.211,.169),.023,19,6)


def lookout():
    frame()
    box(0,0,.453,2.681,.276,.906,20)
    box(0,0,1.612,2.68,.127,1.539,26)
    for i in range(3):
        box((i-1)*.876,-.068,1.624,.814,.049,1.304,27)
    for i in range(4):
        box((i-1.5)*.864,-.084,1.623,.061,.141,1.436,17)
    box(0,-.143,.908,2.703,.267,.087,18)


def bay():
    frame()
    box(0,0,1.18,2.668,.249,2.36,19)
    box(-.445,-.193,1.196,1.36,.281,1.804,17)
    box(-.445,-.328,1.197,1.274,.031,1.722,20)
    for i in range(8):
        box(-.45,-.349,.47+.089*i,.954,.065,.041,18)
    box(-.45,-.357,1.748,.638,.058,.249,26)
    for x in (.54,.74,.94):
        pot(x,-.238,.18,[(0,.062),(1.985,.062)],18,10)
        for z in (.327,1.994):
            box(x,-.191,z,.164,.213,.075,17)


def intake():
    frame()
    box(0,0,1.18,2.67,.271,2.36,20)
    box(0,-.146,1.331,2.129,.168,1.478,16)
    for i in range(10):
        box(0,-.224,.679+i*.146,2.026,.206,.073,19)
    for x in (-1,0,1):
        box(x,-.319,1.33,.069,.061,1.51,17)
    box(0,-.26,2.131,2.278,.529,.113,18)


def roof():
    box(0,0,.105,3,3,.21,17)
    box(0,0,.233,2.988,2.988,.07,20)
    for i in range(7):
        box((i-3)*.463,0,.277,.034,2.967,.053,19)
    for s in (-1,1):
        box(0,s*1.452,.337,2.985,.087,.174,21)
    pot(.812,.551,.231,[(0,.267),(.144,.267),(.156,.174),(.624,.174)],18,12)
    pot(.812,.551,.823,[(0,.274),(.059,.274),(.145,.084)],19,12)


items={
    entrance:("Sheltered access portal","entrance",None,(-3,2.771,0,0)),
    insulated:("Insulated panel wall","insulation",(3,3,.367),(0,2.771,0,0)),
    lookout:("Triple observation window","window",(3,3,.352),(3,2.771,0,0)),
    bay:("Instrument service bay","instruments",(3,3,.493),(-3,-2.771,0,0)),
    intake:("Louvered air intake","intake",(3,3,.554),(0,-2.771,0,0)),
    roof:("Vented roof panel","roof",(3,.278,3),(3,-2.771,0,0)),
}
proxies={"entrance":[proxy(s*1.101,1.176,0,.798,2.352,.368) for s in (-1,1)]+[proxy(0,2.676,0,3,.648,.361)]}
route=[(-5.573,0),(5.573,0)]
