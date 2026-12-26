"""Cartoon Ice Hockey Rink. Grid 2 m with the skating surface at 0.146 m."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("182040 253262 374eb1 6779ea 187384 37b5c5 94e2ef d5f5ff ae264d ec4253 ff8250 ffc643 fff1ba 955232 d3874a fffffa".split())
theme=["cartoon","winter","hockey"]

title="Cartoon Ice Hockey Rink"
category="structure"


def ice():
    box(0,0,.057,2,2,.114,21)
    box(0,0,.13,2,2,.032,23)


def centre():
    ice()
    box(0,0,.148,.098,2,.004,25)
    for i in range(24):
        a=i*pi/12
        b=a+pi/12
        rod((.713*cos(a),.713*sin(a),.141),(.713*cos(b),.713*sin(b),.141),.019,18,6)
    pot(0,0,.144,[(0,.14),(.014,.14)],18,12)


def boards():
    ice()
    box(0,.918,.671,2,.164,1.05,31)
    box(0,.816,.258,2,.056,.224,27)
    box(0,.895,1.184,2,.21,.096,25)
    for x in (-.95,0,.95):
        box(x,.906,1.678,.053,.092,.938,18)
    for x in (-.479,.479):
        box(x,.906,1.682,.952,.041,.916,22)
        for j in (-1,1):
            rod((x+.148*j-.072,.883,1.523),(x+.148*j+.072,.883,1.83),.021,23,6)


def goal():
    ice()
    box(0,.153,.149,2,.063,.006,25)
    for s in (-1,1):
        rod((s*.882,.153,.143),(s*.882,.153,1.381),.046,25,8)
        for z in (.185,1.347):
            rod((s*.882,.153,z),(s*.741,.922,z),.035,24,8)
        for j in range(6):
            z=.296+j*.173
            rod((s*.882,.153,z),(s*.741,.922,z),.016,31,6)
    rod((-.903,.153,1.35),(.903,.153,1.35),.049,25,8)
    for i in range(11):
        x=(i-5)*.148
        rod((x,.922,.142),(x,.922,1.354),.018,20,5)
        rod((x,.922,1.354),(x,.153,1.354),.018,31,5)
    for j in range(8):
        z=.168+j*.17
        rod((-.754,.922,z),(.754,.922,z),.018,21,5)


def bench():
    ice()
    box(0,.942,.654,2,.116,1.016,18)
    for x in (-.823,0,.823):
        box(x,.593,.364,.125,.294,.436,17)
    box(0,.597,.593,1.994,.582,.123,19)
    for x in (-.655,0,.655):
        box(x,.566,.682,.612,.494,.068,25)
        box(x,.841,.921,.591,.131,.389,24)


def blue():
    ice()
    box(0,0,.148,.233,2,.004,18)
    for s in (-1,1):
        box(s*.161,0,.148,.032,2,.004,21)


def gate():
    ice()
    for s in (-1,1):
        x=s*.846
        box(x,.918,.671,.308,.164,1.05,31)
        box(x,.816,.258,.308,.056,.224,27)
        box(x,.895,1.184,.308,.21,.096,25)
        pot(x,.906,1.203,[(0,.091),(.189,.091),(.234,.049)],27,8)


items={
    boards:("Glass dasher wall","rink barrier",None,(-2,2.064,0,0)),
    goal:("Red cage goal","open net",None,(0,2.064,0,0)),
    gate:("Player gate","side exit",None,(2,2.064,0,0)),
    bench:("Substitute bench","team seating",None,(-2,-2.064,0,0)),
    centre:("Faceoff circle","centre spot",None,(0,-2.064,0,0)),
    blue:("Blue line","zone stripe",None,(2,-2.064,0,0)),
}
base=proxy(0,.073,0,2,.146,2)
proxies={
    "centre":[base],
    "blue":[base],
    "goal":[base,proxy(0,.753,-.922,1.496,1.214,.044),proxy(0,1.35,-.513,1.784,.088,.706)]+[proxy(s*.818,.746,-.493,.174,1.2,.764) for s in (-1,1)],
    "bench":[base,proxy(0,.654,-.654,2,1.016,.692)],
    "boards":[base,proxy(0,1.146,-.895,2,2,.21)],
    "gate":[base]+[proxy(s*.846,.787,-.895,.308,1.282,.21) for s in (-1,1)],
}
route=[(-4.362,0),(4.362,0)]
