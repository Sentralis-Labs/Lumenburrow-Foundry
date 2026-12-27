"""Cliff Supply Cable and Landing. Inclined cable between two unequal shore seats."""
from math import cos, pi, sin
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("232737 3e4757 5e7482 8da3a3 c7cac1 633931 905736 c08445 dea654 fac86b d98054 9d5037 184551 206465 28908b 61c5ac 7c3029 d74b34 fff1c4".split())
sides = (-1, 1)

title = "Cliff Supply Cable and Landing"
theme = ["coastal","supply","cable","expedition"]


def ledge():
    # A stepped sandstone nose with hardwood packing under the upper support.
    for i,(x,z,w,d,h,c) in enumerate([(-.221,0,1.722,1.442,.354,27),
        (-.117,.347,1.817,1.518,.239,26),(-.061,.573,2.028,1.471,.326,22),
        (0,.889,2.119,1.568,.153,18)]):
        loft([[(x+w*u,v*d,z+t) for u,v in [(-.5,-.332),(-.356,-.5),(.381,-.5),
               (.5,-.314),(.5,.34),(.344,.5),(-.411,.5),(-.5,.274)]] for t in (0,h)],c)
    for x in (-.606,0,.606):
        box(x,0,1.109,.242,1.491,.182,23)
        for s in sides:
            box(x,s*.638,1.13,.271,.086,.127,21)
    for s in sides:
        rod((.454,s*.491,.479),(.879,s*.491,.915),.084,21,5)


def buffer():
    box(0,0,.111,2.062,1.524,.222,17)
    for y in (-.577,0,.577):
        box(0,y,.254,2.069,.151,.094,21)
    for i in range(9):
        box((i-4)*.233,0,.341,.221,1.551,.118,23 if i%3 else 22)
    for y in (-.691,.691):
        box(.887,y,.611,.157,.152,.576,21)
        rod((.657,y,.358),(.904,y,.812),.055,22,4)
    for z in (.582,.823):
        rod((.837,-.742,z),(.837,.742,z),.113,28,10)
        for s in sides:
            rod((.837,.325*s,z),(.837,.407*s,z),.13,24,10)


def horns():
    for s in sides:
        box(0,s*.513,.07,1.218,.24,.14,21)
        for t in sides:
            rod((t*.503,s*.521,.091),(t*.109,s*.232,2.169),.094,23,4)
            box(t*.474,s*.51,.151,.149,.171,.142,18)
        box(0,s*.415,.86,.842,.178,.117,22)
        box(0,s*.264,2.211,.42,.198,.269,29)
        rod((0,s*.165,2.241),(0,s*.419,2.241),.129,16,10)
        rod((0,s*.349,2.241),(0,s*.453,2.241),.078,25,10)
    box(0,0,.846,.164,1.03,.13,22)
    box(0,0,2.041,.271,.543,.125,21)
    box(0,0,2.24,.42,.414,.167,28)
    for x in sides:
        rod((x*.358,-.387,.867),(x*.219,.298,1.71),.036,21,6)


def cable():
    # The two inclined runs terminate on flat X planes against the paired horns.
    for y in (-.169,.169):
        loft([[(x,y+.034*cos(i*pi/4),z+.034*sin(i*pi/4)) for i in range(8)]
              for x,z in [(-1.79,.834),(1.79,.034)]],17)
        for x in (-1.664,-.913,.913,1.664):
            box(x,y,.434-.4*x/1.79,.086,.081,.097,24)
        for s in sides:
            x = s*.108
            z = .434-.4*x/1.79
            rod((x,y-.051,z+.094),(x,y+.051,z+.094),.071,24,10)
            box(x,y-.057,z,.074,.051,.286,16)
    box(0,0,.291,.333,.54,.114,18)
    box(0,0,.354,.143,.603,.082,30)


def sling():
    box(0,0,.116,1.116,.778,.114,28)
    for x in (-.344,0,.344):
        box(x,0,.391,.329,.557,.492,22 if x else 26)
        for y in (-.221,.221):
            box(x,y,.392,.349,.063,.501,24)
    for i in range(3):
        y = (i-1)*.21
        rod((-.51,y,.732),(.51,y,.732),.114,30 if i%2 else 29,9)
    for x in (-.46,.46):
        box(x,0,.057,.102,.856,.114,25)
        for s in sides:
            rod((x,s*.392,.054),(x,s*.359,.812),.044,28,4)
            rod((x,s*.359,.801),(0,s*.136,1.465),.029,21,7)
            rod((x,s*.367,.829),(x,0,.891),.047,28,4)
    box(0,0,1.473,.216,.415,.134,24)


def capstan():
    box(0,0,.078,1.084,.981,.156,17)
    pot(0,0,.146,[(0,.437),(.103,.437),(.182,.221),(.598,.221),(.688,.459),(.771,.459)],22,12)
    for i in range(5):
        pot(0,0,.343+i*.071,[(0,.243),(.064,.243)],25 if i%2 else 24,12)
    pot(0,0,.903,[(0,.248),(.211,.227)],28,9)
    for i in range(4):
        a = i*pi/2+.276
        x,y = cos(a),sin(a)
        rod((0,0,1.014),(.836*x,.836*y,1.014),.056,23,6)
        rod((.656*x,.656*y,1.014),(.881*x,.881*y,1.014),.072,21,6)
    rod((.178,-.096,.468),(.632,-.444,.229),.027,24,6)
    pot(.603,-.408,.126,[(0,.091),(.197,.081)],19,8)


def sled():
    for y in (-.343,.343):
        box(0,y,.084,1.684,.135,.168,21)
        rod((.795,y,.097),(1.103,y,.453),.091,23,5)
        rod((1.087,y,.435),(1.213,0,.433),.067,24,6)
        for i in range(4):
            x = (i-1.5)*.439
            box(x,y,.336,.071,.096,.513,22)
        box(0,y,.589,1.529,.089,.089,29)
    for i in range(7):
        box((i-3)*.237,0,.208,.219,.852,.107,23)
    rod((1.112,0,.43),(1.351,0,.436),.052,16,8)
    pot(1.343,0,.371,[(0,.106),(.133,.106)],18,8)


def semaphore():
    box(0,0,.096,.811,.631,.192,27)
    box(0,0,.226,.666,.571,.113,26)
    box(0,0,1.196,.171,.178,1.901,23)
    for s in sides:
        rod((s*.276,0,.242),(0,0,.877),.049,22,4)
        rod((0,-.161,1.692),(s*.574,-.161,1.692+s*.391),.065,21,4)
        box(s*.578,-.161,1.692+s*.391,.283,.095,.424,33 if s>0 else 30)
        box(s*.578,-.215,1.692+s*.391,.298,.037,.076,34)
    rod((0,-.051,1.692),(0,-.211,1.692),.137,18,9)
    rod((0,-.196,1.692),(0,-.246,1.692),.088,25,9)
    pot(0,0,2.118,[(0,.144),(.172,.144),(.241,.059)],28,8)


items = {
    ledge: ("High cable sandstone seat","cliff rock bearing",(1.898,1.2,1.436),(-2,1.563,0,0)),
    buffer: ("Lower roller stop wharf","landing bumper",None,(2,1.563,0,0)),
    horns: ("Twin horn cable terminal","terminal supports",(.651,2.194,.864),[(-2,1.563,1.2,0),(2,1.563,.4,0)]),
    cable: ("Inclined shuttle and twin lines","cable trolley",None,(0,1.563,2.606,0)),
    sling: ("Canvas supply sling","cargo rolls", (1.041,.849,.794),(0,1.563,1.3,0)),
    capstan: ("Four bar hauling capstan","rope capstan",(.899,1.064,.922),(-2.391,-1.689,0,0)),
    sled: ("Shore drag sled","runner haulage",(1.678,.586,.798),(-.187,-1.498,0,0)),
    semaphore: ("Haul release semaphore","flag signal",(.654,1.977,.551),(2.513,-1.522,0,0)),
}
proxies = {
    "buffer": [proxy(0,.2,0,2.069,.4,1.529),proxy(.84,.678,0,.18,.508,1.437)],
    "cable": [proxy(0,.401,0,.334,.306,.551)],
}
route = [(-3.411,0),(3.411,0)]
